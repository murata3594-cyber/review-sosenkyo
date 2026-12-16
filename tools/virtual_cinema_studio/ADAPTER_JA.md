# VCS R05.3 選択式導入

対象: 承認済み製品3D素材の検収のみ、実測の代用禁止。
既存CURRENT、独立審査、素材権利、事実確認、既存公開ゲートは変更しない。台本や記事の制作・保守を描画jobへ自動昇格させない。既存実写必須箇所のCG代用は禁止。軍事例は他ジャンルの制作規則ではない。

固定エンジンとゲートは公開リポジトリには含めない。権限のあるローカル環境で別途用意された固定パッケージのディレクトリを --studio-root で指定する。

`python tools/virtual_cinema_studio/vcs_adapter.py verify-installation --studio-root <LOCAL_APPROVED_STUDIO>`

続いて validate --plan PLAN --mode preview、preflight --plan PLAN --mode preview --asset-receipt RECEIPT、検収では verify-output --plan PLAN --mode preview --out OUTPUT。公開repoは全コマンドに --studio-root を追加。計画・素材SHA・利用根拠・案件別採用承認を先に照合。アダプターは描画・課金・公開を実行しない。GPU実描画・視聴・Final Cut Pro実機検収は未合格。FCPXMLは素材クリップ集であり完成タイムラインではない。

回帰検査: `python tools/virtual_cinema_studio/test_vcs_adapter.py`。
