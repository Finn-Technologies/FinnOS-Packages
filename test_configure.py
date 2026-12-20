import unittest

from configure import CHANNEL, GUIDES, PLACEHOLDER, SERVER, configure


OPTIONS = """[options]
IgnorePkg   = gtk2 gtk4 gtkmm3  # toolkit exclusions
IgnorePkg = weston sway
NoExtract = usr/share/doc/* usr/share/man/*
SigLevel = Required DatabaseOptional
"""
BASE = """[core]
Include = /etc/pacman.d/mirrorlist

[extra]
Include = /etc/pacman.d/mirrorlist

[multilib]
Include = /etc/pacman.d/mirrorlist
"""


class ConfigurationTest(unittest.TestCase):
    def test_default_and_offline(self):
        for section in (f"[finnos]\nSigLevel = Required\nServer = {PLACEHOLDER}\n",
                        "# [finnos] (offline fallback)\n# SigLevel = Required\n",
                        "", CHANNEL):
            with self.subTest(section=section):
                result = configure(OPTIONS + section + BASE)
                self.assertEqual(configure(result), result)
                self.assertEqual(result.count(CHANNEL), 1)
                self.assertEqual(result.count(SERVER), 1)
                self.assertTrue(result.endswith(BASE))
                self.assertIn("IgnorePkg   = gtk2 gtkmm3 # toolkit exclusions", result)
                self.assertIn("IgnorePkg = weston sway", result)
                self.assertIn("SigLevel = Required DatabaseOptional", result)
                self.assertLess(result.index("usr/share/doc/*"), result.index(GUIDES))
                self.assertLess(result.index(GUIDES), result.index(CHANNEL))

    def test_no_ignored_packages_or_document_filter(self):
        self.assertEqual(configure("[options]\n" + BASE),
                         "[options]\n" + GUIDES + "\n" + CHANNEL + "\n" + BASE)

    def test_custom_mirror_or_signature_policy_requires_review(self):
        for special in ("[finnos]\nInclude = /etc/custom\n", CHANNEL * 2,
                        CHANNEL.replace(SERVER, "file:///school"), CHANNEL + "Server = another\n",
                        CHANNEL.replace("Required TrustedOnly", "Never"), "[broken\n"):
            with self.assertRaises(ValueError):
                configure(OPTIONS + special + BASE)
        with self.assertRaises(ValueError):
            configure("[options]\n")


if __name__ == "__main__":
    unittest.main()
