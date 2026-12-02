//
//  SubscriptionTests.swift
//  SubTrackTests
//
//  Created by ömer kumek on 2.12.2026.
//

import Foundation
import Testing
@testable import SubTrack

struct SubscriptionTests {
    @Test
    func copyingSubscriptionDoesNotChangeOriginal() {
        let original = Subscription(
            id: UUID(),
            name: "Netflix",
            amount: Decimal(string: "9.99")!,
            currency: .usd,
            period: .monthly,
            nextRenewal: Date(),
            category: .entertainment
        )

        var copy = original
        copy.amount = Decimal(string: "12.34")!

        #expect(original.amount == Decimal(string: "9.99")!)
    }
}
