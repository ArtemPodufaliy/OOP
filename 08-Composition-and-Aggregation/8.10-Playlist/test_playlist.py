
import unittest
from playlist import Playlist, Song


class TestPlaylist(unittest.TestCase):
    def setUp(self):
        self.playlist = Playlist("Музика")
        self.playlist.add(Song("Перша"))

    def test_shallow_copy_shares_song(self):
        copied = self.playlist.shallow_copy()
        copied.songs()[0].title = "Змінено"

        self.assertEqual(self.playlist.songs()[0].title, "Змінено")

    def test_deep_copy_has_independent_song(self):
        copied = self.playlist.deep_copy()
        copied.songs()[0].title = "Інша"

        self.assertEqual(self.playlist.songs()[0].title, "Перша")

    def test_songs_returns_tuple(self):
        self.assertIsInstance(self.playlist.songs(), tuple)

    def test_wrong_object(self):
        with self.assertRaises(TypeError):
            self.playlist.add("не пісня")


if __name__ == "__main__":
    unittest.main()
