//
//  CurrencyTests.swift
//  SubTrackTests
//
//  Created by ömer kumek on 2.12.2026.
//

import Testing
@testable import SubTrack

struct CurrencyTests {
    @Test
    func usdRawValueCreatesUSD() {
        #expect(Currency(rawValue: "USD") == .usd)
    }

    @Test
    func tryRawValueCreatesLira() {
        #expect(Currency(rawValue: "TRY") == .lira)
    }

    @Test
    func eurRawValueCreatesEur() {
        #expect(Currency(rawValue: "EUR") == .eur)
    }

    @Test
    func unknownRawValueIsNil() {
        #expect(Currency(rawValue: "XYZ") == nil)
    }

    @Test
    func liraSymbolIsTL() {
        #expect(Currency.lira.symbol == "₺")
    }
}
