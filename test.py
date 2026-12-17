def robot_echo(word, count):
    """
    指定された単語（word）を、指定された回数（count）だけ
    スペース区切りで繰り返した文字列を返す関数。
    """
    # 単語の後ろにスペースを入れ、それをcount回繰り返します（末尾の空白も許容）
    return (word + " ") * count


def main():
    """
    プログラムのエントリポイント（メイン処理）。
    robot_echo関数を呼び出して結果を表示します。
    """

    # ターミナルに結果を出力
    print(robot_echo("ニンゲン", 5))


# このスクリプトが直接実行された場合のみmain()を実行する
if __name__ == "__main__":
    main()