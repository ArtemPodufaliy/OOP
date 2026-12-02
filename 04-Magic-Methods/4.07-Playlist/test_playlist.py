
"""Тести для класу Playlist."""

import unittest

from playlist import Playlist


class TestPlaylist(unittest.TestCase):

    def test_length(self):
        playlist = Playlist(["Пісня 1", "Пісня 2"])

        self.assertEqual(len(playlist), 2)

    def test_index_and_slice(self):
        playlist = Playlist(["A", "B", "C"])

        self.assertEqual(playlist[0], "A")
        self.assertEqual(playlist[1:], Playlist(["B", "C"]))

    def test_contains(self):
        playlist = Playlist(["A", "B"])

        self.assertIn("A", playlist)
        self.assertNotIn("C", playlist)

    def test_add_playlists(self):
        a = Playlist(["A"])
        b = Playlist(["B"])

        self.assertEqual(a + b, Playlist(["A", "B"]))
        self.assertEqual(a, Playlist(["A"]))

    def test_add_song(self):
        playlist = Playlist(["A"])
        result = playlist
        result += "B"

        self.assertEqual(result, Playlist(["A", "B"]))
        self.assertEqual(playlist, Playlist(["A"]))

    def test_invalid_song(self):
        with self.assertRaises(ValueError):
            Playlist(["A", ""])


if __name__ == "__main__":
    unittest.main()
