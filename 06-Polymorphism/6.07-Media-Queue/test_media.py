
"""Тести для медіафайлів."""

import unittest

from media import Media, Song, Podcast, Video, MediaQueue


class TestMedia(unittest.TestCase):

    def test_song(self):
        song = Song("Моя пісня", 3)

        self.assertEqual(song.play(), "Грає пісня: Моя пісня")

    def test_podcast(self):
        podcast = Podcast("Розмова", 20)

        self.assertEqual(podcast.duration(), 20)

    def test_video(self):
        video = Video("Урок", 15)

        self.assertEqual(video.play(), "Відтворюється відео: Урок")

    def test_total_duration(self):
        queue = MediaQueue()

        queue.add(Song("Пісня", 3))
        queue.add(Podcast("Подкаст", 10))
        queue.add(Video("Відео", 7))

        self.assertEqual(queue.total_duration(), 20)

    def test_play_all(self):
        queue = MediaQueue()
        queue.add(Song("Пісня", 3))
        queue.add(Video("Відео", 7))

        self.assertEqual(
            queue.play_all(),
            ["Грає пісня: Пісня", "Відтворюється відео: Відео"]
        )

    def test_empty_queue(self):
        queue = MediaQueue()

        self.assertEqual(queue.total_duration(), 0)
        self.assertEqual(queue.play_all(), [])

    def test_inheritance(self):
        self.assertIsInstance(Song("Пісня", 3), Media)

    def test_invalid_duration(self):
        with self.assertRaises(ValueError):
            Video("Відео", -5)


if __name__ == "__main__":
    unittest.main()
