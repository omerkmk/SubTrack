//
//  AppCoordinator.swift
//  SubTrack
//
//  Created by ömer kumek on 23.12.2026.
//

import UIKit

final class AppCoordinator: Coordinator {

    private let window: UIWindow
    private var summaryCoordinator: SummaryCoordinator?

    init(window: UIWindow) {
        self.window = window
    }

    func start() {
        let navigationController = UINavigationController()
        let summaryCoordinator = SummaryCoordinator(navigationController: navigationController)
        self.summaryCoordinator = summaryCoordinator
        summaryCoordinator.start()

        window.rootViewController = navigationController
        window.makeKeyAndVisible()
    }
}
