# Quloud Technical Notes 固体物理・日本語版の推敲案

対象: `quemix/quloud-technical-notes` の `technical-notes` ブランチ、基準コミット `c2bed5dad4b5adc8a6f528dff59098cd4129dfe6`。

日本語の本文・章扉・目次41本を1ファイルずつGeminiに渡して推敲した。初めの6本は改稿全文、残りの35本は差し替え候補を受け取り、元のRSTと照合して反映した。重複出力、リンク、数式ロール、強調など、取り込み時に見つかったマークアップ上の問題は修正した。明確に一致しない置換候補は適用していない。

## 内容と適用方法

- `solid/`: 差し替え用のRST 41本。図などの既存アセットは入っていないため、リポジトリ内で使う。
- `solid-ja-gemini.patch`: 同じ変更のGitパッチ。RSTの差し替えとパッチ適用はどちらか一方でよい。
- 対象外: 推敲済みの `crystal_structure.rst` と `lattice.rst`、転送用の `coordinates.rst` と `periodic.rst`。英訳カタログやアセットも未変更。

リポジトリのルートで、作業ツリーがクリーンであることを確認してから実行する。

```bash
git switch -c review/solid-ja-gemini
git apply --check /path/to/solid-ja-gemini.patch
git apply /path/to/solid-ja-gemini.patch
git diff --check
```

## 検証

- リポジトリ指定の Sphinx 8.2.3 で日本語版の全体を `-E -W` 付きでビルドし、警告なし。ブロック数式、コードブロック、図参照先と外部URLを既存版と照合した。
- 明示ラベル・式ラベル・図ラベル・引用定義を保持し、Quloud Examplesから参照される確認済みのフラグメント18個が生成HTMLに残ることを確認した。
- 英語版もビルドできるが、日本語が変わった41ページすべてが `published.json` で英訳の更新待ちになる。日英の内容を揃えて公開するには、英訳カタログの更新が必要。
- GitHubへの書き込み、マージ、公開は行っていない。
