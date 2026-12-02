//
//  PeriodTests.swift
//  SubTrackTests
//
//  Created by ömer kumek on 2.12.2026.
//

import Testing
@testable import SubTrack

struct PeriodTests {
    @Test
    func monthlyTitleIsAylik() {
        #expect(Period.monthly.title == "Aylık")
    }

    @Test
    func yearlyTitleIsYillik() {
        #expect(Period.yearly.title == "Yıllık")
    }
}
