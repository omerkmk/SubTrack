//
//  Category.swift
//  SubTrack
//
//  Created by ömer kumek on 1.12.2026.
//

import Foundation

enum Category {
    case entertainment
    case music
    case cloud
    case productivity
    case other

    var title: String {
        switch self {
        case .entertainment: return "Eğlence"
        case .music: return "Müzik"
        case .cloud: return "Bulut"
        case .productivity: return "Verimlilik"
        case .other: return "Diğer"
        }
    }
}
