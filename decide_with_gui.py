import collections
import random
import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QComboBox,
    QMessageBox
)


class DecidingObject:
    # 抽選させたい要素をbase_listに追加する
    base_list = []
    loop_time = 100  # default

    def __init__(self):
        pass

    def add(cls, candidate):
        """
        抽選対象要素をリストに追加する。

        candidate: 追加する抽選対象の文字列
        """
        if candidate == "" or candidate is None:
            pass
        cls.base_list.append(candidate)

    def change_loop_time(cls, selected_times):
        """
        ランダム抽出回数の決定を行う。
        ID:0および異常入力の場合は、デフォルトの100を適用。

        selected_times: 一意のID
        """
        if selected_times == 1:
            cls.loop_time = 1000
        elif selected_times == 2:
            cls.loop_time = 10000
        elif selected_times == 3:
            cls.loop_time = 100000
        elif selected_times == 4:
            cls.loop_time = 114514
        elif selected_times == 5:
            cls.loop_time = 364364
        else:
            pass


def add_candidate():
    candidate = main_text.text()
    decide.add(candidate)

    main_text.clear()

    # 抽選対象要素の表示ウインドウの更新（既存消去のうえポップする）
    co_window_candidate = QLabel(f"{candidate}")
    co_layout.addWidget(co_window_candidate)
    co_window.setLayout(co_layout)
    co_window.close()
    co_window.show()


def change_loop_time():
    selected_times = main_times.currentIndex()
    decide.change_loop_time(selected_times)


def decide_one():
    result_list = []
    # 非効率かもしれないが、重複排除のため別変数を配置
    fixed_base_list = list(set(decide.base_list))

    # 抽選対象が2個以上なければ動作させないようにする
    if len(fixed_base_list) > 1:
        for i in range(decide.loop_time):
            result_list.append(random.choice(fixed_base_list))
        result = collections.Counter(result_list).most_common()

        main_window.close()
        co_window.close()

        choosed = result[0]
        next_one = result[1]

        result_top_label = QLabel("抽選の結果、以下の候補に決定しました。")
        result_choosed = QLabel(f"{choosed[0]}")
        style_choosed = """QLabel {
                color:            #000000;
                font-size:        20px;
                background-color: #f5deb3;
                text-align: center;
            }
        """
        result_choosed.setStyleSheet(style_choosed)
        result_choosed_time = QLabel(f"（ランダム選出回数：{decide.loop_time}回中 {choosed[1]}回）")
        result_next_one = QLabel(f"2位は、{next_one[0]}（{next_one[1]}回選出）でした。")

        result_button = QPushButton("完了")
        result_button.clicked.connect(end_all)

        result_layout = QVBoxLayout()
        result_layout.addWidget(result_top_label)
        result_layout.addWidget(result_choosed)
        result_layout.addWidget(result_choosed_time)
        result_layout.addWidget(result_next_one)

        # 以下は、抽選候補が3個以上ある場合のみ
        if len(result) > 2:
            result_others = QLabel(f"3位は、{result[2][0]}（{result[2][1]}回選出）でした。")
            result_layout.addWidget(result_others)

        result_layout.addWidget(result_button)

        result_window.setLayout(result_layout)

        result_window.show()

    else:
        error_msg = QMessageBox()
        error_msg.setWindowTitle("抽選候補が不足しています！ - Easy-Random-Deciding-Tool")
        error_msg.setText("抽選候補は2個以上追加する必要があります。")
        error_msg.exec()


def end_all():
    """
    全ての処理の終了
    """
    result_window.close()


decide = DecidingObject()
qapp = QApplication(sys.argv)

# 主ウインドウ（抽選対象入力・追加・抽選実行）オブジェクトの定義
main_window = QWidget()
main_window.setWindowTitle("Easy-Random-Deciding-Tool")
main_window.resize(500, 200)

# 副ウインドウ（抽選対象一覧）オブジェクトの定義
co_window = QWidget()
co_window.setWindowTitle("抽選候補一覧 - Easy-Random-Deciding-Tool")
co_window.resize(200, 200)

# 抽選結果表示ウィンドウの定義
result_window = QWidget()
result_window.setWindowTitle("抽選結果 - Easy-Random-Deciding-Tool")
result_window.resize(200, 200)

main_label = QLabel("抽選させたい候補を入力してください。候補の追加が完了したら、『抽選を実行』を押下します。")
main_text = QLineEdit()

main_times = QComboBox()
main_times.addItem("試行回数：100回")
main_times.addItem("試行回数：1,000回")
main_times.addItem("試行回数：10,000回")
main_times.addItem("試行回数：100,000回")
main_times.addItem("試行回数：114,514回")
main_times.addItem("試行回数：364,364回")
main_times.currentIndexChanged.connect(change_loop_time)

main_button_add = QPushButton("追加")
main_button_draw_lots = QPushButton("抽選を実行")

co_window_candidate = QLabel("候補一覧：")

# on_click時の関数指定
main_button_add.clicked.connect(add_candidate)
main_button_draw_lots.clicked.connect(decide_one)

main_layout = QVBoxLayout()
main_layout.addWidget(main_label)
main_layout.addWidget(main_text)
main_layout.addWidget(main_times)
main_layout.addWidget(main_button_add)
main_layout.addWidget(main_button_draw_lots)

co_layout = QVBoxLayout()
co_layout.addWidget(co_window_candidate)

main_window.setLayout(main_layout)
co_window.setLayout(co_layout)

main_window.show()
co_window.show()

sys.exit(qapp.exec())
