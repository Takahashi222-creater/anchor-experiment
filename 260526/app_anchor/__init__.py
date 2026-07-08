from otree.api import *
import random


# =========================
# 定数
# =========================
class C(BaseConstants):
    NAME_IN_URL = 'app_anchor'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


# =========================
# 必須クラス
# =========================
class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):

    # アンカー値
    my_anchor = models.IntegerField()

    # 比較質問
    my_compare = models.StringField(
        choices=[
            ['high', '高い'],
            ['low', '低い']
        ]
    )

    # 推定値
    my_estimate = models.IntegerField(
        label='国連加盟国におけるアフリカ諸国の割合（％）を推定してください'
    )


# =========================
# アンカー設定
# =========================
def set_anchor(player: Player):
    player.my_anchor = random.choice([10, 65])


# =========================
# ページ
# =========================
class Introduction(Page):

    @staticmethod
    def vars_for_template(player: Player):
        return {}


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
        return dict(anchor=player.my_anchor)


class Results(Page):

    @staticmethod
    def vars_for_template(player: Player):
        return dict(
            anchor=player.my_anchor,
            estimate=player.my_estimate
        )


class Explanation(Page):

    @staticmethod
    def vars_for_template(player: Player):
        # アンカー値に基づいて詳細説明を作成
        actual_percentage = 28
        if player.my_anchor == 10:
            anchor_explanation = "今回の実験では、最初に「10」という比較的低い数値が設定されました。このため、アフリカ諸国の割合を比較的低く見積もった可能性があります。"
        else:
            anchor_explanation = "今回の実験では、最初に「65」という比較的高い数値が設定されました。このため、アフリカ諸国の割合を比較的高く見積もった可能性があります。"
        
        return dict(
            anchor=player.my_anchor,
            estimate=player.my_estimate,
            anchor_explanation=anchor_explanation,
            actual_percentage=actual_percentage
        )


# =========================
# ページ順（最後に書く！！！）
# =========================
page_sequence = [
    Introduction,
    AnchorPage,
    ComparePage,
    EstimatePage,
    Results,
    Explanation
]