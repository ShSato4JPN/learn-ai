import numpy as np
import matplotlib.pyplot as plt
import japanize_matplotlib

def rnn_memory_test():
  # 文の長さ（単語間の距離）を定義
  lengths = np.arange(5, 101, 5)
  print(lengths)
  print(-lengths) # 配列の要素全てにマイナスをつける

  # RNN は距離が伸びるほど指数関数的に忘れる（勾配消失のシミュレーション）
  # 距離 ３０　を過ぎたあたりで保持率が急落するモデル
  rnn_retention = np.exp(-lengths / 30)
  print(rnn_retention)

  # Transformer は Attention により距離に関わらず情報を保持できる
  transformer_retention = np.ones_like(lengths) * 0.95

  plt.figure(figsize=(10, 6))

  # データのプロット
  plt.plot(lengths, rnn_retention, 'ro-', label="従来のRNN（記憶が薄れる）")
  plt.plot(lengths, transformer_retention, 'g^-', label="Transformer（距離に依存しない記憶）")

  # グラフの装飾（日本語のラベル）
  plt.title("情報の保持率の比較: RNN vs Transformer", fontsize=15)
  plt.xlabel("単語間の距離（文の長さ）", fontsize=12)
  plt.ylabel("情報の保持率（0.0 - 1.0）", fontsize=12)

  plt.legend()
  plt.grid(True, alpha=0.3, linestyle="--")

  # 補足説明のテキストを追加
  plt.annotate('RNN は長い文になると\n最初の方を忘れてしまう', xy=(60, 0.15), xytext=(70, 0.35), arrowprops=dict(facecolor="black", shrink=0.05, width=1))

  plt.show()

# 実行
rnn_memory_test()
