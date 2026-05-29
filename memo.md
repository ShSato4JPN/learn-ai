# AI 周り勉強メモ

---

## RNN と LLM の違い

| 項目 | RNN | LLM |
| ------ | ----- | ----- |
| 正式名称 | Recurrent Neural Network（再帰型ニューラルネットワーク） | Large Language Model（大規模言語モデル） |
| 処理方式 | 文頭から順次処理（逐次） | 全体を一度に並列処理 |
| 速度 | 遅い | 速い |
| サイズ | 軽量 | 大容量 |
| 特徴 | 文脈を保持しながら処理 | 大規模データを事前学習済み |

---

## Python 環境構築（Mac）

Mac には標準で Python がインストールされているが、バージョン管理のためにバージョン管理ツールを使うことが推奨される。

### 手順

1. **Homebrew** のインストール

2. **pyenv** のインストール

   ```bash
   brew install pyenv
   ```

3. **pyenv** のパスの設定

   ```bash
   echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
   echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
   echo 'eval "$(pyenv init -)"' >> ~/.zshrc
   ```

4. グローバル設定

   ```bash
   pyenv global 3.12.8
   ```
