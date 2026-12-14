from project.task_8_10.playlist import Playlist
from project.task_8_10.song import Song


def test_shallow_copy_shares_songs():
    playlist = Playlist([Song("Old")])

    playlist.shallow_copy().songs[0].title = "New"

    assert playlist.songs[0].title == "New"


def test_deep_copy_does_not_share_songs():
    playlist = Playlist([Song("Old")])

    playlist.deep_copy().songs[0].title = "New"

    assert playlist.songs[0].title == "Old"


def test_adding_to_copy_keeps_original():
    playlist = Playlist()

    playlist.shallow_copy().add(Song("Song"))

    assert playlist.songs == ()
