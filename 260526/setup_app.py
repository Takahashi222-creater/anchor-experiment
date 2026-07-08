import os

APP_NAME = "app_anchor"

os.makedirs(APP_NAME, exist_ok=True)

with open(f"{APP_NAME}/__init__.py", "w", encoding="utf-8") as f:
    f.write("""from otree.api import *
import random

class C(BaseConstants):
    NAME_IN_URL = 'app_anchor'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    my_anchor = models.IntegerField()

    my_compare = models.StringField(
        choices=[['high', 'この数値より大きい'], ['low', 'この数値より小さい']]
    )

    my_estimate = models.IntegerField()


def set_anchor(player: Player):
    player.my_anchor = random.choice([10, 65])


class AnchorPage(Page):

    @staticmethod
    def vars_for_template(player: Player):
        set_anchor(player)
        return dict(anchor=player.my_anchor)


class ComparePage(Page):
    form_model = 'player'
    form_fields = ['my_compare']

    @staticmethod
    def vars_for_template(player: Player):
        return dict(anchor=player.my_anchor)


class EstimatePage(Page):
    form_model = 'player'
    form_fields = ['my_estimate']

    @staticmethod
    def vars_for_template(player: Player):
        return {}


class Results(Page):

    @staticmethod
    def vars_for_template(player: Player):
        return dict(anchor=player.my_anchor, estimate=player.my_estimate)


page_sequence = [
    AnchorPage,
    ComparePage,
    EstimatePage,
    Results
]
""")

print("app_anchor 作成完了")