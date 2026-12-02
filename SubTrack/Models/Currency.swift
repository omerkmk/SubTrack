//
//  Currency.swift
//  SubTrack
//
//  Created by ömer kumek on 1.12.2026.
//

import Foundation

enum Currency: String {
    case lira = "TRY"
    case usd = "USD"
    case eur = "EUR"

    var symbol: String {
        switch self {
        case .lira: return "₺"
        case .usd: return "$"
        case .eur: return "€"
        }
    }
}
