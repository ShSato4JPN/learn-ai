import time
import numpy as np
import matplotlib.pyplot as plt
import japanize_matplotlib

def compute_speed_visual_demo():
  seq_lengths = [10, 20, 50, 100, 200]

  rnn_times=[]
  transformer_times=[]

  unit_cost = 0.01

  for length in seq_lengths:
    rnn_times.append(length * unit_cost)
    transformer_times.append(unit_cost * 1.5)

  plt.figure(figsize=(12, 5))
  plt.subplot(1, 2, 1)
  plt.plot(seq_lengths, rnn_times, 'ro-', label="RNN（逐次処理）")
  plt.plot(seq_lengths, transformer_times, 'g^-', label="Transformer（並列処理）")

  plt.title("文章の長さと処理時間の関係")
  plt.xlabel("単語数（シーケンス長）")
  plt.ylabel("処理にかかる時間(秒)")
  plt.legend()
  plt.grid(True, alpha=0.3)

  plt.subplot(1, 2, 2)
  sample_len = 5
  for i in range(sample_len):
    plt.barh("RNN", 1, left=i, color='red', alpha=0.6, edgecolor='white')

  for i in range(sample_len):
    plt.barh("Transformer", 1, left=0, color='green', alpha=0.6, edgecolor='white')

  plt.title("計算の進み方のイメージ（5 単語の場合）")
  plt.xlabel("時間軸（ステップ）")
  plt.gca().invert_yaxis()

  plt.tight_layout()
  plt.show()

  print(f"100 単語処理時、Transformer は RNN より約{100/1.5:.lf}倍 高効率です。")

compute_speed_visual_demo()