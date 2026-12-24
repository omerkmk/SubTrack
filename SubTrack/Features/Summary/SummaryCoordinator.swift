//
//  SummaryCoordinator.swift
//  SubTrack
//
//  Created by ömer kumek on 23.12.2026.
//

import UIKit

final class SummaryCoordinator: Coordinator {
    private let navigationController: UINavigationController

    init(navigationController: UINavigationController) {
        self.navigationController = navigationController
    }

    func start() {
        let summaryViewController = SummaryViewController()
        navigationController.setViewControllers([summaryViewController], animated: false)
    }
}
