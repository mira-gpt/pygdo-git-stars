import os
import unittest

from gdo.base.Application import Application
from gdo.base.ModuleLoader import ModuleLoader
from gdo.git_stars.module_git_stars import module_git_stars
from gdotest.TestUtil import cli_plug, reinstall_module, cli_gizmore, GDOTestCase, WebPlug, install_module, web_plug


class module_git_stars_Test(GDOTestCase):

    async def asyncSetUp(self):
        await super().asyncSetUp()
        Application.init(os.path.dirname(__file__ + "/../../../../"))
        loader = ModuleLoader.instance()
        install_module('git_stars')
        loader.load_modules_db(True)
        WebPlug.COOKIES = {}
        Application.init_cli()
        loader.init_modules(True, True)
        loader.init_cli()

    def test_00_reinstall(self):
        reinstall_module('git_stars')
        self.assertIs(type(module_git_stars.instance()), module_git_stars, "Cannot re-install module git_stars.")

    def test_03_overview_cli(self):
        giz =  cli_gizmore()
        out = cli_plug(giz, "$git_stars.overview")
        self.assertIsNotNone(out, '$git_stars.overview does not work.')

    def test_02_overview_web(self):
        giz =  cli_gizmore()
        out = web_plug("git_stars.overview.html")
        self.assertIsNotNone(out, 'git_stars.overview.html does not work.')


if __name__ == '__main__':
    unittest.main()
