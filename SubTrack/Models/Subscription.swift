//
//  Subscription.swift
//  SubTrack
//
//  Created by ömer kumek on 2.12.2026.
//

import Foundation

struct Subscription {
    let id: UUID
    var name: String
    var amount: Decimal
    var currency: Currency
    var period: Period
    var nextRenewal: Date
    var category: Category
}
