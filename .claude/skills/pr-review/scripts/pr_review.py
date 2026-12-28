#!/usr/bin/env python3
"""SubTrack PR review aracı.

Komutlar:
  start [ozet]   review/<ozet>-pr-review.md dosyasını checklist'ten oluşturur
                 (--force: onaylı kod için yeniden review)
  test           birim testleri HEAD'in temiz kopyasında çalıştırır, ham sonucu O1 ve O2'ye yazar
  finish         rapor eksiksizse kararı yazar (approved / changes-requested)
  status         HEAD için review durumunu gösterir
  install        git pre-push hook'unu kurar

Hook'ların çağırdıkları:
  claude-hook    PreToolUse: review yoksa oturumun push/PR komutunu engeller
  prompt-hook    UserPromptSubmit: kullanıcı PR/push isterse uyarır
  pre-push       git hook'u: Claude oturumunu engeller, geliştiriciyi uyarır
"""
import json
import os
import re
import shlex
import subprocess
import sys
import tarfile
import tempfile

SKILL_REL = ".claude/skills/pr-review"
REVIEW_DIR = "review"
PLACEHOLDER = "KANIT YAZ"
OLD_FINDINGS = "\n## Önceki turların bulguları\n"
SCHEME = "SubTrack"
UNIT_TESTS = "SubTrackTests"
DESTINATION = os.environ.get(
    "PR_REVIEW_DESTINATION", "platform=iOS Simulator,name=iPhone 16,OS=18.5"
)
# Bu uzantılardan biri değiştiyse test sonucu "N/A" geçilemez.
CODE_SUFFIXES = (
    ".swift", ".pbxproj", ".plist", ".storyboard", ".xib", ".xcconfig",
    ".entitlements", ".xcscheme", ".xcdatamodeld", ".xcstrings", ".strings",
)
ITEM = re.compile(r"^- \[([ xX])\] \*\*([ONK]\d+)\*\* (.*)$")
NO_REVIEW = "Review yapılmadı"


class ReviewError(Exception):
    pass


# --- git -------------------------------------------------------------------

def git(*args, cwd=None, check=True):
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise ReviewError(f"git {' '.join(args)}: {p.stderr.strip()}")
    return p.stdout.strip() if p.returncode == 0 else None


def toplevel(cwd=None):
    return git("rev-parse", "--show-toplevel", cwd=cwd, check=False)


def base_ref(root):
    for ref in ("origin/main", "main"):
        if git("rev-parse", "--verify", "-q", ref + "^{commit}", cwd=root, check=False):
            return ref
    raise ReviewError("main dalı bulunamadı.")


def changed_files(root, start, end):
    out = git("-c", "core.quotePath=false", "diff", "--name-only", "--no-renames",
              start, end, "--", ".", f":(exclude){REVIEW_DIR}", cwd=root)
    return out.splitlines() if out else []


def same_content(root, a, b):
    """a ve b arasında review/ dışında fark yoksa True."""
    p = subprocess.run(
        ["git", "diff", "--quiet", a, b, "--", ".", f":(exclude){REVIEW_DIR}"],
        cwd=root, capture_output=True)
    return p.returncode == 0


def dirty_files(root):
    out = git("-c", "core.quotePath=false", "status", "--porcelain", "--untracked-files=all",
              "--", ".", f":(exclude){REVIEW_DIR}", cwd=root)
    return out.splitlines() if out else []


# --- rapor -----------------------------------------------------------------

def parse(text):
    """(başlık alanları, maddeler) döndürür. Madde: (id, işaretli mi, metin)."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep:
                meta[key.strip()] = value.strip()
    items = []
    for line in text.splitlines():
        found = ITEM.match(line)
        if found:
            items.append((found[2], found[1] in "xX", found[3]))
    return meta, items


def findings_text(text):
    return text.partition("\n## Bulgular\n")[2].partition(OLD_FINDINGS)[0]


def template_items():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "checklist.md")
    with open(path, encoding="utf-8") as f:
        return parse(f.read())[1]


def problems(root, text):
    """Rapor eksikse nedenlerini listeler. Boş liste: rapor eksiksiz."""
    meta, items = parse(text)
    result = []
    titles = {i[0]: i[2].rpartition(" — ")[0] for i in template_items()}
    expected = list(titles)
    actual = [i[0] for i in items]
    for item_id in expected:
        if actual.count(item_id) != 1:
            result.append(f"{item_id}: raporda tam bir kez olmalı ({actual.count(item_id)} kez var)")
    findings = findings_text(text)
    evidence = {}
    for item_id, checked, body in items:
        title = titles.get(item_id, "") + " — "
        if not body.startswith(title):
            result.append(f"{item_id}: madde metni checklist'tekiyle aynı değil")
            continue
        proof = body[len(title):].strip()
        evidence[item_id] = proof
        if not proof or PLACEHOLDER in proof:
            result.append(f"{item_id}: kanıt yazılmamış")
        if not checked and not re.search(rf"\b{item_id}\b", findings):
            result.append(f"{item_id}: işaretsiz ama Bulgular bölümünde karşılığı yok")
    if "ÖZET YAZ" in text:
        result.append("Özet yazılmamış")
    if not findings.strip() or "BULGU YAZ" in findings:
        result.append('Bulgular bölümü boş (bulgu yoksa "Bulgu yok" yaz)')
    commit, base = meta.get("commit", ""), meta.get("base", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit) or not re.fullmatch(r"[0-9a-f]{40}", base):
        result.append("Başlıktaki commit ya da base geçersiz")
        return result
    if any(f.endswith(CODE_SUFFIXES) or ".xcdatamodeld/" in f
           for f in changed_files(root, base, commit)):
        # O1 (derleme), test kalsa da geçebilir; O2 yalnız başarılı sonuçla geçer.
        for item_id, raw in (("O1", "** TEST "), ("O2", "** TEST SUCCEEDED **")):
            checked = any(i[0] == item_id and i[1] for i in items)
            if checked and raw not in evidence.get(item_id, ""):
                result.append(f"{item_id}: kod değişti, ham test sonucu yok (`test` komutunu çalıştır)")
    return result


def verdict_of(text):
    return "changes-requested" if any(
        i[0].startswith("O") and not i[1] for i in parse(text)[1]) else "approved"


def reports(root, sha=None):
    """Çalışma klasöründeki raporlar; sha verilirse o commit'tekiler de."""
    folder = os.path.join(root, REVIEW_DIR)
    names = set()
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if name.endswith("-pr-review.md"):
            names.add(name)
            with open(os.path.join(folder, name), encoding="utf-8", errors="replace") as f:
                yield f"{REVIEW_DIR}/{name}", f.read()
    listed = git("-c", "core.quotePath=false", "ls-tree", "--name-only", sha, REVIEW_DIR + "/",
                 cwd=root, check=False) if sha else ""
    for path in (listed or "").splitlines():
        if path.endswith("-pr-review.md") and os.path.basename(path) not in names:
            yield path, (git("show", f"{sha}:{path}", cwd=root) or "") + "\n"


def check(root, sha):
    """(onaylı mı, açıklama)"""
    reason = f"{NO_REVIEW}: {sha[:7]} için review/ altında rapor yok."
    branch = git("branch", "--show-current", cwd=root)
    for name, text in reports(root, sha):
        meta, _ = parse(text)
        commit = meta.get("commit", "")
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            continue
        if not same_content(root, commit, sha):
            if meta.get("branch") == branch and NO_REVIEW in reason:
                reason = (f"{NO_REVIEW}: {name} {commit[:7]} içindi, "
                          f"sonra kod değişti ({sha[:7]}).")
        elif meta.get("verdict") == "pending" or problems(root, text):
            reason = f"{NO_REVIEW}: {name} tamamlanmamış."
        elif verdict_of(text) != "approved" or meta.get("verdict") != "approved":
            reason = f"Review onay vermedi: {name} içinde açık Önemli bulgu var."
        else:
            return True, f"Review onaylı: {name}"
    return False, reason


# --- komutlar --------------------------------------------------------------

def slugify(value):
    value = value.replace("I", "ı").replace("İ", "i").lower()
    value = value.translate(str.maketrans("çğıöşü", "cgiosu"))
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")


def current_report(root):
    branch = git("branch", "--show-current", cwd=root)
    for name, text in reports(root):
        if parse(text)[0].get("branch") == branch:
            return os.path.join(root, name), text
    raise ReviewError("Bu dal için rapor yok. Önce `start` çalıştır.")


def save(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def cmd_start(root, args):
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    branch = git("branch", "--show-current", cwd=root)
    if not branch or branch == "main":
        raise ReviewError("Review bir özellik dalında yapılır (main ya da kopuk HEAD değil).")
    base_name = base_ref(root)
    head = git("rev-parse", "HEAD", cwd=root)
    base = git("merge-base", base_name, "HEAD", cwd=root)
    files = changed_files(root, base, head)
    if not files:
        raise ReviewError(f"{base_name} ile bu dal arasında commit'lenmiş değişiklik yok.")

    existing = None
    try:
        existing = current_report(root)
    except ReviewError:
        pass
    if existing and not args:
        path = existing[0]
    else:
        slug = slugify(" ".join(args) or branch.split("/", 1)[-1])
        if not slug:
            raise ReviewError("Geçerli bir özet adı ver, ör. `start ozet-listesi`.")
        path = os.path.join(root, REVIEW_DIR, slug + "-pr-review.md")
        if existing and existing[0] != path:
            raise ReviewError(f"Bu dalın raporu zaten var: {os.path.relpath(existing[0], root)}. "
                              "Yeniden review için özet adı vermeden `start` çalıştır.")
        if os.path.exists(path) and not existing:
            raise ReviewError(f"{os.path.relpath(path, root)} başka bir dala ait. Farklı bir özet adı ver.")

    old = ""
    if existing:
        meta = parse(existing[1])[0]
        if meta.get("commit") == head and meta.get("verdict") == "pending":
            print("Rapor zaten açık, kaldığın yerden devam et.")
            print_scope(root, path, base, head, base_name, files)
            return 0
        if not force and check(root, head)[0]:
            print(f"Bu kod zaten onaylı: {os.path.relpath(path, root)} (yeniden: start --force)")
            return 0
        findings = findings_text(existing[1]).strip()
        if findings and findings != "Bulgu yok" and "BULGU YAZ" not in findings:
            old = f"### {meta.get('commit', '')[:7]}\n\n" + \
                "\n".join(("> " + line).rstrip() for line in findings.splitlines()) + "\n\n"
        old += existing[1].partition(OLD_FINDINGS)[2].strip()

    with open(os.path.join(root, SKILL_REL, "checklist.md"), encoding="utf-8") as f:
        body = f.read()
    title = os.path.basename(path)[: -len("-pr-review.md")]
    text = (f"---\nbranch: {branch}\nbase: {base}\ncommit: {head}\nverdict: pending\n---\n\n"
            f"# PR review: {title}\n\n{body}")
    if old:
        text = text.rstrip() + "\n" + OLD_FINDINGS + "\n" + old.strip() + "\n"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    save(path, text)
    print_scope(root, path, base, head, base_name, files)
    return 0


def print_scope(root, path, base, head, base_name, files):
    print(f"Rapor: {os.path.relpath(path, root)}")
    print(f"Aralık: {base[:7]}..{head[:7]} ({base_name})")
    print("Değişen dosyalar:")
    for name in files:
        print("  " + name)
    dirty = dirty_files(root)
    if dirty:
        print("DİKKAT: commit'lenmemiş dosyalar review kapsamında değil:")
        for line in dirty:
            print("  " + line)


def cmd_test(root, _args):
    path, text = current_report(root)
    head = git("rev-parse", "HEAD", cwd=root)
    if parse(text)[0].get("commit") != head:
        raise ReviewError("HEAD değişti. Önce `start` ile yeni tur aç.")
    fd, log_path = tempfile.mkstemp(prefix="pr-review-test-", suffix=".log")
    # Commit'lenmemiş dosyalar sonucu etkilemesin diye HEAD'in temiz kopyası test edilir.
    with os.fdopen(fd, "w") as log, tempfile.TemporaryDirectory(prefix="pr-review-") as tmp:
        archive = os.path.join(tmp, "head.tar")
        git("archive", "-o", archive, head, cwd=root)
        source = os.path.join(tmp, "src")
        with tarfile.open(archive) as tar:
            tar.extractall(source)
        code = subprocess.run(
            ["xcodebuild", "test", "-project", "SubTrack.xcodeproj", "-scheme", SCHEME,
             "-destination", DESTINATION, "-parallel-testing-enabled", "NO",
             "-derivedDataPath", os.path.join(tmp, "derived"),
             f"-only-testing:{UNIT_TESTS}"],
            cwd=source, stdout=log, stderr=subprocess.STDOUT).returncode
    with open(log_path, encoding="utf-8", errors="replace") as f:
        output = f.read()
    result = re.findall(r"^\*\* .* \*\*$", output, re.M)
    raw = result[-1] if result else f"xcodebuild sonuç satırı yok (çıkış kodu {code})"
    counts = re.findall(r"Test run with .*", output)
    passed = code == 0 and raw == "** TEST SUCCEEDED **"
    errors = re.findall(r"^.*error: .*$", output, re.M)
    built = passed or ("Testing started" in output or bool(counts))

    proofs = {
        "O1": (built, f"`{raw}`"),
        "O2": (passed, f"`{raw}` {counts[-1] if counts else 'test sayısı okunamadı'}"),
    }
    titles = {i[0]: i[2].rpartition(" — ")[0] for i in template_items()}
    path, text = current_report(root)  # test sürerken yazılanlar kaybolmasın
    lines = []
    for line in text.splitlines():
        m = ITEM.match(line)
        if m and m[2] in proofs:
            ok, proof = proofs[m[2]]
            line = f"- [{'x' if ok else ' '}] **{m[2]}** {titles[m[2]]} — {proof}"
        lines.append(line)
    save(path, "\n".join(lines) + "\n")

    print(raw)
    if counts:
        print(counts[-1])
    for line in errors[:10]:
        print(line)
    print("Log:", log_path)
    return 0 if passed else 1


def cmd_finish(root, _args):
    path, text = current_report(root)
    commit = parse(text)[0].get("commit", "")
    head = git("rev-parse", "HEAD", cwd=root)
    if not same_content(root, commit, head):
        raise ReviewError("Review başladıktan sonra kod değişti. `start` ile yeni tur aç.")
    missing = problems(root, text)
    if missing:
        print("Rapor eksik:")
        for line in missing:
            print("  - " + line)
        return 1
    verdict = verdict_of(text)
    save(path, re.sub(r"^verdict: .*$", f"verdict: {verdict}", text, count=1, flags=re.M))
    print(f"{os.path.relpath(path, root)}: {verdict}")
    return 0


def cmd_status(root, _args):
    ok, reason = check(root, git("rev-parse", "HEAD", cwd=root))
    print(reason)
    if not os.path.exists(pre_push_path(root)):
        print("UYARI: git pre-push hook'u kurulu değil. `install` çalıştır.")
    return 0 if ok else 1


def pre_push_path(root):
    return os.path.join(
        git("rev-parse", "--path-format=absolute", "--git-path", "hooks", cwd=root), "pre-push")


def cmd_install(root, _args):
    path = pre_push_path(root)
    content = (
        "#!/bin/sh\n"
        "# pr-review: skill'in pre-push kontrolünü çağırır.\n"
        f'script="$(git rev-parse --show-toplevel)/{SKILL_REL}/scripts/pr_review.py"\n'
        'if [ ! -f "$script" ]; then\n'
        "  while read -r _ sha ref _; do\n"
        '    case "$sha$ref" in *[!0]*refs/heads/*) ;; *) continue ;; esac  # silme, etiket\n'
        '    echo "Review yapılmadı: bu dalda pr-review skill\'i yok." >&2\n'
        '    [ -z "$CLAUDECODE" ] || exit 1\n'
        "  done\n"
        "  exit 0\n"
        "fi\n"
        'exec /usr/bin/python3 "$script" pre-push "$@"\n')
    if os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as f:
            if "# pr-review:" not in f.read():
                raise ReviewError(f"{path} zaten var ve bu skill'e ait değil; dokunulmadı.")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    save(path, content)
    os.chmod(path, 0o755)
    print("Kuruldu:", path)
    return 0


# --- hook'lar --------------------------------------------------------------

def clean(command):
    """Heredoc gövdelerini ve yorumları atar."""
    command = command.replace("\\\n", " ")
    # Heredoc gövdesi dosya içeriğidir, komut değil.
    command = re.sub(r"(<<-?\s*(['\"]?)([\w.-]+)\2[^\n]*\n).*?^\t*\3[ \t]*$", r"\1", command,
                     flags=re.S | re.M)
    # Yorumları at, tırnak içindeki # işaretine dokunma.
    command = re.sub(r"""('[^']*'|"(?:\\.|[^"\\])*"|\\.)|(?<!\S)#[^\n]*""",
                     lambda m: m[1] or "", command, flags=re.S)
    return command


def substitutions(command):
    """Çift tırnak içindekiler dahil $(...) ve `...` alt komutları; tek tırnak içi metindir."""
    text = re.sub(r"""("(?:\\.|[^"\\])*")|'[^']*'|\\.""",
                  lambda m: re.sub(r"\\.", "", m[1] or "", flags=re.S), command, flags=re.S)
    return [a or b for a, b in re.findall(r"\$\((.*?)\)|`(.*?)`", text, re.S)]


def segments(command):
    """Kabuk komutunu basit komutlara böler (tırnak içini komut saymaz)."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|()\n")
        lexer.whitespace = " \t\r"
        lexer.whitespace_split = True
        lexer.commenters = ""
        result = [[]]
        for token in lexer:
            if token and all(c in ";&|()\n" for c in token):
                result.append([])
            else:
                result[-1].append(token)
        return result
    except ValueError:
        # Kapanmamış tırnak vb.: satır ve ayraçlara göre kaba bölme.
        return [part.split() for part in re.split(r"[;&|()\n]+", command)]


WRAPPERS = ("command", "env", "exec", "time", "sudo", "nohup", "eval",
            "then", "do", "else", "if", "while", "!", "{")
MOVES_HEAD = ("checkout", "switch", "commit", "merge", "rebase", "reset", "pull",
              "cherry-pick", "revert", "am")


def positional(words, with_value):
    """Seçenekleri ve değerlerini atar, kalan kelimeleri verir."""
    result, skip = [], False
    for word in words:
        if skip:
            skip = False
        elif word.startswith("-") and len(word) > 1:
            skip = word in with_value
        else:
            result.append(word)
    return result


def push_refs(words):
    """git push'un gönderdikleri: (yerel ref, hedef dal). Etiket ve silme sayılmaz."""
    if {"--delete", "-d", "--dry-run", "-n"} & set(words):
        return []
    refspecs = positional(words, ("-o", "--push-option", "--repo", "--receive-pack", "--exec"))[1:]
    if not refspecs:
        return [] if "--tags" in words else [("HEAD", "")]
    if refspecs[0] == "tag":
        return []
    pairs = [r.lstrip("+").partition(":")[::2] for r in refspecs]
    return [(src, (dst or src).replace("refs/heads/", "", 1)) for src, dst in pairs
            if src and not src.startswith("refs/tags/")]


def publishes(command, cwd, moved=False):
    """Her push / PR için (klasör, ref, push'un hedef dalı ya da None, HEAD önce değişti mi)."""
    command, previous = clean(command), cwd
    for words in segments(command):
        while words and (re.match(r"^\w+=", words[0]) or words[0] in WRAPPERS):
            words = words[1:]
        if words and words[0] in ("timeout", "gtimeout"):
            words = positional(words[1:3], ("-s", "-k"))[1:] + words[3:]
        if not words:
            continue
        name = os.path.basename(words[0])
        if name in ("bash", "sh", "zsh") and len(words) > 2 and re.match(r"-\w*c$", words[1]):
            yield from publishes(words[2], cwd, moved)
        elif " " in words[0]:  # eval "git push"
            yield from publishes(words[0], cwd, moved)
        elif name == "cd" and len(words) > 1:
            target = previous if words[1] == "-" else os.path.join(cwd, os.path.expanduser(words[1]))
            if os.path.isdir(target):  # değilse (`cd "$X"`) aynı klasörde say
                previous, cwd = cwd, target
        elif name == "git":
            where, i = cwd, 1
            while i < len(words) and words[i].startswith("-"):
                if words[i] == "-C" and i + 1 < len(words):
                    where = os.path.join(where, os.path.expanduser(words[i + 1]))
                i += 2 if words[i] in ("-C", "-c", "--git-dir", "--work-tree") else 1
            action = words[i] if i < len(words) else ""
            moved = moved or action in MOVES_HEAD
            if action == "push":
                where = where if os.path.isdir(where) else cwd
                for ref, target in push_refs(words[i + 1:]):
                    yield where, ref, target, moved
        elif name == "gh":
            args = positional(words[1:], ("-R", "--repo"))
            if args[:1] == ["pr"] and args[1:2] and args[1] in ("create", "new"):
                m = re.search(r"(?:^| )(?:--head|-H)[ =](?:[^ :]+:)?([^ ]+)", " ".join(words))
                yield cwd, m[1] if m else "HEAD", None, moved
            elif args[:1] == ["api"] and re.search(r"/pulls( |$)", " ".join(args)) and \
                    any(re.match(r"-f|-F|--field|--raw-field|--input|.*POST", w) for w in words):
                yield cwd, "HEAD", None, moved
    for inner in substitutions(command):
        yield from publishes(inner, cwd, moved)


def common_dir(cwd):
    return git("rev-parse", "--path-format=absolute", "--git-common-dir", cwd=cwd, check=False)


def guarded_root(cwd):
    """cwd bu projenin bir kopyası ya da worktree'siyse kökü, değilse None."""
    if not os.path.isdir(cwd) or common_dir(cwd) != common_dir(os.path.dirname(__file__) or "."):
        return None
    return toplevel(cwd)


HOW = "Önce pr-review skill'ini çalıştır (.claude/skills/pr-review/SKILL.md)."


TO_MAIN = "main'e doğrudan push yok (CLAUDE.md). Dal aç, PR ile birleştir."


def cmd_claude_hook():
    data = json.load(sys.stdin)
    cwd = data.get("cwd") or os.getcwd()
    if data.get("tool_name") == "Bash":
        found = list(publishes(data.get("tool_input", {}).get("command", ""), cwd))
    else:  # settings.json'daki matcher yalnız PR açan araçları gönderir
        head = data.get("tool_input", {}).get("head") or "HEAD"
        found = [(cwd, head.rpartition(":")[2], None, False)]
    for where, ref, target, moved in found:
        root = guarded_root(where)
        if not root:
            continue
        if moved:
            print("Push/PR, HEAD'i değiştiren bir git komutuyla (commit, checkout...) aynı satırda. "
                  "Hangi kodun gideceği önceden bilinemiyor; push/PR'ı ayrı komutta çalıştır.",
                  file=sys.stderr)
            return 2
        is_push = target is not None
        if is_push and git("rev-parse", "-q", "--verify", f"refs/tags/{ref}", cwd=root, check=False):
            continue
        if is_push and target in ("", "HEAD"):
            target = git("branch", "--show-current", cwd=root)
        if target == "main":
            print(TO_MAIN, file=sys.stderr)
            return 2
        # Okunamayan ref ($DAL gibi) için HEAD'e bakılır; pre-push gerçek commit'i denetler.
        names = [ref] if is_push else [ref, "origin/" + ref]
        sha = next(filter(None, (git("rev-parse", "-q", "--verify", n + "^{commit}", cwd=root,
                                     check=False) for n in names)), None)
        if not sha and not is_push and not re.search(r"[$`]", ref):
            print(f"{NO_REVIEW}: PR dalı bulunamadı ({ref}).", file=sys.stderr)
            return 2
        sha = sha or git("rev-parse", "HEAD", cwd=root)
        if is_push and not git("rev-list", "-n", "1", sha, "--not", "--remotes", cwd=root):
            continue  # yeni commit yok
        ok, reason = check(root, sha)
        if not ok:
            print(f"{reason} Push ve PR engellendi. {HOW} "
                  "Bu engeli aşmaya çalışma; kullanıcıya \"Review yapılmadı\" de.", file=sys.stderr)
            return 2
    return 0


PR_WORD = r"\b(?:pr|pull request)(?:['’]\w{1,3})?\b(?!\s*review)"
OPEN = r"(?:aç(?!ık)|oluştur|create|open)"
WANTS_PR = re.compile(
    PR_WORD + r"[^.?!\n]{0,30}\b" + OPEN + r"|\b" + OPEN + r"\w*\b[^.?!\n]{0,20}" + PR_WORD + r"|" +
    PR_WORD + r"\s+(?:yap|at|gönder)|"
    r"\bpush['’]?(?:la|\w{0,2}\s*(?:et|ed|yap|at|gönder))", re.I)


def cmd_prompt_hook():
    data = json.load(sys.stdin)
    prompt = data.get("prompt", "")
    if "<task-notification>" in prompt or not WANTS_PR.search(prompt):
        return 0
    root = guarded_root(data.get("cwd") or os.getcwd())
    if not root or git("branch", "--show-current", cwd=root) == "main":
        return 0
    ok, reason = check(root, git("rev-parse", "HEAD", cwd=root))
    if not ok:
        print(json.dumps({
            "systemMessage": f"⚠️ {reason}",
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": f"pr-review kapısı: {reason} Kullanıcı push/PR istiyorsa yanıtına "
                                     f"bu uyarıyla başla ve review'u öner. {HOW}",
            }}, ensure_ascii=False))
    return 0


def cmd_pre_push():
    root = toplevel()
    failures = []
    for line in sys.stdin:
        _local, sha, remote, _remote_sha = line.split()
        if set(sha) == {"0"} or not remote.startswith("refs/heads/"):
            continue  # dal silme ve etiketler
        if remote == "refs/heads/main" and os.environ.get("CLAUDECODE"):
            print(TO_MAIN, file=sys.stderr)
            return 1
        if not git("rev-list", "-n", "1", sha, "--not", "--remotes", cwd=root):
            continue  # uzakta olmayan yeni commit yok
        ok, reason = check(root, sha)
        if not ok:
            failures.append(reason)
    if not failures:
        return 0
    for reason in failures:
        print(f"⚠️  {reason}", file=sys.stderr)
    if os.environ.get("CLAUDECODE"):
        print(f"Claude oturumu review olmadan push yapamaz. {HOW}", file=sys.stderr)
        return 1
    print("Push devam ediyor. PR açmadan önce Claude'a \"PR review yap\" de.", file=sys.stderr)
    return 0


def main():
    name, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    hooks = {"claude-hook": (cmd_claude_hook, 2), "prompt-hook": (cmd_prompt_hook, 0),
             "pre-push": (cmd_pre_push, 1 if os.environ.get("CLAUDECODE") else 0)}
    if name in hooks:
        run, on_error = hooks[name]
        try:
            return run()
        except Exception as e:  # kapı bozulursa Claude durur, geliştirici durmaz
            print(f"pr-review kapısı çalışamadı: {e}", file=sys.stderr)
            return on_error
    commands = {"start": cmd_start, "test": cmd_test, "finish": cmd_finish,
                "status": cmd_status, "install": cmd_install}
    if name not in commands:
        print(__doc__)
        return 2
    try:
        root = toplevel()
        if not root:
            raise ReviewError("Burası bir git deposu değil.")
        return commands[name](root, args)
    except ReviewError as e:
        print(f"HATA: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
