import random

from project.task_6_1.circle import Circle
from project.task_6_1.rectangle import Rectangle
from project.task_6_1.shape_utils import total_area
from project.task_6_1.triangle import Triangle
from project.task_6_2.broadcast import broadcast
from project.task_6_2.email_notifier import EmailNotifier
from project.task_6_2.push_notifier import PushNotifier
from project.task_6_2.sms_notifier import SmsNotifier
from project.task_6_3.chorus import chorus
from project.task_6_3.duck import Duck
from project.task_6_3.person import Person
from project.task_6_3.robot import Robot
from project.task_6_4.card import Card
from project.task_6_4.crypto import Crypto
from project.task_6_4.paypal import PayPal
from project.task_6_5.pipeline import Pipeline
from project.task_6_5.trim_formatter import TrimFormatter
from project.task_6_5.upper_formatter import UpperFormatter
from project.task_6_6.describe import describe
from project.task_6_7.media_queue import MediaQueue
from project.task_6_7.song import Song
from project.task_6_7.video import Video
from project.task_6_8.largest import largest
from project.task_6_9.elements import BulletList, Heading, Paragraph
from project.task_6_9.html_document import Html
from project.task_6_9.markdown import Markdown
from project.task_6_9.plain_text import PlainText
from project.task_6_10.archer import Archer
from project.task_6_10.battle import battle
from project.task_6_10.mage import Mage
from project.task_6_10.warrior import Warrior


def show_first_half():
    """Show tasks 6.1 - 6.5."""
    shapes = [Circle(1), Rectangle(2, 3), Triangle(3, 4, 5)]
    print(total_area(shapes))

    notifiers = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    print(broadcast(notifiers, "Ivan", "Your order has been delivered"))

    print(chorus([Duck(), Robot(), Person(), 42]))

    for method in [Card(), PayPal(), Crypto()]:
        print(method.pay(1000))

    pipeline = Pipeline([TrimFormatter(), UpperFormatter()])
    print(pipeline.format("  hello  "))


def show_second_half():
    """Show tasks 6.6 - 6.10."""
    for value in [1, 2.5, "text", [1], {}, None]:
        print(describe(value))

    queue = MediaQueue()
    queue.add(Song("Song", 200))
    queue.add(Video("Video", 600))
    print(queue.total_duration(), queue.play_all())

    print(largest([3, 9, 2]), largest(["aa", "b"], key=len))

    elements = [Heading("Title"), Paragraph("Text"), BulletList(("a",))]
    for document in [PlainText(), Markdown(), Html()]:
        print(document.render(elements))

    team = [Warrior(10), Mage(30, 20),
            Archer(15, lambda: random.random() > 0.3)]
    print(battle(team, 300))


if __name__ == "__main__":
    show_first_half()
    show_second_half()
