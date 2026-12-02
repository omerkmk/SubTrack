//
//  Period.swift
//  SubTrack
//
//  Created by ömer kumek on 1.12.2026.
//

import Foundation

enum Period {
    case monthly
    case yearly

    var title: String {
        switch self {
        case .monthly: return "Aylık"
        case .yearly: return "Yıllık"
        }
    }
}
