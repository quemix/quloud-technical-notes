.. _hermann-mauguin-symbols:

対称要素とHermann–Mauguin記号
==============================

たとえばチタン酸バリウムの正方晶相には :math:`P4mm` という空間群の記号が付く。
中央の :math:`4` は結晶を90度回して重ねられる軸の向きを、後ろの二つの :math:`m` は鏡映で重なる面の法線方向を示す。
こうした対称操作のもとで向きが変わらないベクトルを調べると、この相で分極を取りうる方向が分かる。

**前提知識**: :ref:`結晶の対称操作<crystal-symmetry-operations>`、:ref:`空間群<crystal-space-group>` と :ref:`点群<crystal-point-group>`、:ref:`らせん操作と映進操作<screw-and-glide>`、:ref:`中心並進<centring-translation>`。

**学習目標**:

* 国際記号の各欄を、慣用単位胞の方向と対称操作に対応させる。
* 空間群の記号から点群を求め、操作を合成して点群の位数を数える。
* 同じ物質の各相について、分極が許される方向を記号から読み取る。

.. _symmetry-elements:

対称操作と対称要素
------------------

同じ種類の原子が元の配置に重なる変換が対称操作である。対称要素は、その操作を特徴づける
軸・面・点などの幾何学的要素と、それを共有する操作の組を指す。例えば正方形を90度回すことは
操作であり、正方形の中心を通り紙面に垂直な直線はその回転軸である [IUCrSymmetryElements]_。

.. list-table:: 記号に現れる主な対称要素
   :header-rows: 1

   * - 記号
     - 対称要素と、それに対応する操作
   * - :math:`n`
     - :math:`n` 回軸。軸のまわりに :math:`360^\circ/n` 回す。結晶で許される回転次数は1、2、3、4、6。
   * - :math:`\bar n`
     - 回反軸。回転の後に軸上の点について反転する。特に :math:`\bar1` は反転中心、:math:`\bar2` は鏡映面に相当する。
   * - :math:`m`
     - 鏡映面。面に垂直な変位だけ符号を変える。
   * - :math:`n_p`
     - らせん軸。回転に加え、軸方向の並進周期の :math:`p/n` だけ進む。例えば :math:`4_1` を4回施すと1周期進む。
   * - :math:`a,b,c,n,d`
     - 映進面。鏡映に面内の並進が加わる。:math:`a,b,c` ではそれぞれの軸に沿って慣用胞の辺の半分だけ進む。

:math:`n` 映進では面内の対角方向に半周期、ダイヤモンド映進 :math:`d` では対応する
慣用胞の対角ベクトルの4分の1だけ進む。例えば :math:`(001)` 面内なら並進成分の例は
それぞれ :math:`(\tfrac12,\tfrac12,0)`、:math:`(\tfrac14,\tfrac14,0)` である。
らせん軸上の点や映進面内の点も並進で別の点へ移る。
回転軸では軸上の点が動かないのに対し、らせん軸や映進面では軸や面が集合として保たれても個々の点は移動する。この違いを押さえると、回転軸との違いがはっきりする。

.. _hm-symbol-directions:

国際記号の欄と結晶の方向
------------------------

Hermann–Mauguin記号（国際記号）では、空間群の先頭の大文字が慣用単位胞の格子点の配列を表す。
:math:`P` は基本格子、:math:`A,B,C` はそれぞれ対応する一対の面の中心、
:math:`I` は体心、:math:`F` は全ての面の中心に追加の格子点をもつ。
:math:`R` は菱面体格子を表し、六方軸表示では胞内に3個分の格子点を含む。
追加の格子点の座標は\ :ref:`中心並進<centring-translation>`\ で決まる。

大文字に続く欄では、数字は回転軸の方向、面の文字はその面の **法線** の方向を表す。
同じ欄の :math:`n/m` は、その方向に :math:`n` 回軸があり、その軸に垂直な鏡映面もあることを示す。
各欄の代表方向を下表に示す。軸と同じ対称性で移り合う方向も含めて読む [ITASymbols]_。

.. list-table:: 慣用設定で各欄が指す方向（実格子の3指数）
   :header-rows: 1

   * - 格子系と設定
     - 第1
     - 第2
     - 第3
   * - 三斜
     - 特定の方向なし（:math:`1,\bar1`）
     - —
     - —
   * - 単斜（独立軸 :math:`b`）
     - :math:`[100]` の欄は1
     - :math:`[010]`
     - :math:`[001]` の欄は1
   * - 直方（斜方）
     - :math:`[100]`
     - :math:`[010]`
     - :math:`[001]`
   * - 正方
     - :math:`[001]`
     - :math:`[100]`
     - :math:`[110]`
   * - 六方（六方軸）
     - :math:`[001]`
     - :math:`[100]`
     - :math:`[210]`
   * - 菱面体（六方軸）
     - :math:`[001]`
     - :math:`[100]`
     - —
   * - 立方
     - :math:`\langle100\rangle`
     - :math:`\langle111\rangle`
     - :math:`\langle110\rangle`

単斜では独立軸以外の1を短縮記号で省く。例えば :math:`P\,1\,2_1\,1` は :math:`P2_1` となる。
三方晶系には菱面体格子の結晶と六方基本格子の結晶があり、三回の主軸が共通する。
六方軸での第2・第3方向は底面内で30度ずれている。立方晶系は等価な体対角線に三回軸をもつので、
立方晶の第2欄にある :math:`3` や :math:`\bar3` が識別の手掛かりになる。

立方晶の :math:`Pm\bar3m` は短縮記号で、完全記号は :math:`P\,4/m\,\bar3\,2/m` である。
第1欄を完全記号に戻すと、立方体の面の法線方向にある四回軸と、それに垂直な鏡映面を読み取れる。
第2欄は体対角線方向の三回回反軸、第3欄は面対角線方向の二回軸とそれに垂直な鏡映面である。

.. _space-group-to-point-group:

空間群から点群へ
----------------

座標変換を\ :ref:`線形部分と並進部分<symmetry-operation-parts>`\ に分けると、
並進部分は原点の行き先を、線形部分は二点間の変位がどの向きに移るかを決める。
分率座標 :math:`\boldsymbol s`、整数行列 :math:`W`、並進 :math:`\boldsymbol w` を使えば、

.. math::
   :label: hm-linear-part

   \boldsymbol s'=W\boldsymbol s+\boldsymbol w,\qquad
   \boldsymbol s'_2-\boldsymbol s'_1=W(\boldsymbol s_2-\boldsymbol s_1).

空間群の全操作から異なる線形行列 :math:`W` を重複なく集めると点群になる。
記号上は先頭の格子記号を除き、らせん軸を同じ次数の回転軸に、映進面を鏡映面に置き換える。
たとえば :math:`P2_1/c` は :math:`2/m` になる。らせん操作と回転、映進操作と鏡映は並進部分だけが異なり、
式\ :eq:`hm-linear-part`\ の右の式が示すとおり、二点間の変位は並進部分によらず :math:`W` だけで変換されるからである。

**正方晶の例**　:math:`4mm` の第1欄から :math:`c` 軸まわりの90度回転 :math:`C`、
第2欄から :math:`[100]` に垂直な面での鏡映 :math:`M` を取る。分率座標の列に作用する行列は

.. math::
   :label: hm-four-mirror

   C=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix},\qquad
   M=\operatorname{diag}(-1,1,1).

:math:`C^4=M^2=I`、:math:`MC=C^{-1}M` なので、積はすべて :math:`C^j` または
:math:`C^jM`\ （:math:`j=0,1,2,3`）に整理できる。前者は異なる4つの回転（恒等操作を含む）、
後者は異なる4鏡映で、点群の位数は8である。例えば :math:`CM` は
:math:`(x,y,z)\mapsto(-y,-x,z)`、すなわち :math:`[110]` に垂直な面での鏡映になる。
記号の第3欄まで、最初の二つの操作から再現できた。

**立方晶の例**　完全記号の :math:`4/m` から座標軸まわりの90度回転と、それに垂直な鏡映
（:math:`c` 軸なら :math:`(x,y,z)\mapsto(x,y,-z)`）を取る。
:math:`\bar3` からは、体対角線まわりの巡回置換と反転の積 :math:`(x,y,z)\mapsto(-z,-x,-y)` を取る。
この回反を3回施すと反転になり、反転と回反の積は巡回置換になる。座標軸に垂直な鏡映を
巡回置換で移せば、どの成分の符号も単独で変えられる。90度回転に符号反転を組み合わせれば
二成分の交換もできる。したがって全ての符号付き置換が生成される。逆に各生成元は符号付き置換なので、
ほかの形の行列は積から生じない。:math:`m\bar3m` の位数は

.. math::
   :label: hm-cubic-order

   3!\,2^3=48

である。三軸の移し方が6通り、各軸の正の向きの移し方が独立に2通りずつある。

.. _space-group-type-number:

空間群型と設定
--------------

三次元の通常の結晶の空間群は、右手系を保つ座標変換で同じ型に移るものをまとめると
230種類の空間群型に分かれる。国際表の番号はこの型に付く。軸の名前を変えると、
同じ番号でも国際記号が変わりうる。
例えばNo. 38の標準設定 :math:`Amm2` では二回軸が :math:`c` に平行である。
同じ構造を :math:`C2mm` の設定で書けば二回軸は :math:`a` に平行になる。
二つの設定をつなぐ軸の取り方は\ :secref:`擬立方表記と空間群の設定<pseudocubic-settings>`\ にまとめてある。

.. _polar-point-groups:

極性点群と極性軸
----------------

点群が一様な分極を許す条件は、全ての操作で同じ向きと大きさを保つ非零の極性ベクトルがあることだ。
分極を結晶軸に沿う成分の列 :math:`\boldsymbol p` で表すと、その条件は

.. math::
   :label: hm-polar-invariant

   W\boldsymbol p=\boldsymbol p\quad(\text{全ての }W).

:math:`4mm` では式\ :eq:`hm-four-mirror`\ の回転だけで :math:`p_x=p_y=0` が従う。
鏡映も :math:`p_z` を保つので :math:`c` は極性軸になる。反転を含む点群では式の左辺は
反転で :math:`-\boldsymbol p` となり、この条件を満たす非零ベクトルはない。

極性点群は :math:`1,2,m,mm2,4,4mm,3,3m,6,6mm` の10種類である。
:math:`1` ではどの方向も、:math:`m` では鏡映面内のどの方向も許される。
残る8種類では許される方向が1本の軸に限られる。反転を欠く点群でも、例えば :math:`222` では
直交する二回軸の全てが同時に保つ非零の方向はない。分極の大きさや電場での反転可能性には
対称性以外の情報が要る（\ :secref:`反転対称性と分極<inversion-and-polarization>`）。

説明用の事例：BaTiO₃の4相
--------------------------

常圧のBaTiO₃は冷却すると立方晶、正方晶、直方晶、菱面体晶の順に相を変える [Bull2021]_。
対称性の変化を切り出すため、一辺4 Åの立方体でBaを頂点、Tiを体心、Oを各面の中心に置く。
下表はTiだけを分率座標で :math:`\delta=0.01` ずらした模型である。
spglib 2.8.0 [Togo2024Spglib]_ に5原子の胞を入力し、距離の許容差を :math:`10^{-5}` Åに取った。
表の記号は標準慣用胞での表記で、:math:`A,R` はその胞の中心化を示す。
操作数は全相で5原子の基本胞を使い、式\ :eq:`hm-linear-part`\ の異なる行列を数えた。

.. list-table:: Ti変位に対して残る対称性。方向は出発した立方胞の軸で表す。
   :header-rows: 1

   * - Ti変位 :math:`/\delta`
     - 標準設定の空間群（番号）
     - 点群
     - 異なる :math:`W` の数
   * - :math:`(0,0,0)`
     - :math:`Pm\bar3m` (221)
     - :math:`m\bar3m`
     - 48
   * - :math:`(0,0,1)`
     - :math:`P4mm` (99)
     - :math:`4mm`
     - 8
   * - :math:`(0,1,1)`
     - :math:`Amm2` (38)
     - :math:`mm2`
     - 4
   * - :math:`(1,1,1)`
     - :math:`R3m` (160)
     - :math:`3m`
     - 6

:math:`[001]` 変位では軸を逆向きにする反転と水平鏡映が失われ、軸まわりの :math:`4mm` が残る。
:math:`[011]` 変位を保つ操作にはその方向の二回軸と2枚の鏡映面があるが、四回軸は失われる。
:math:`[111]` ではその体対角線を保つ三回軸と3枚の鏡映面が残る。
直方晶と菱面体晶では極性軸の向きも変わるため、冷却に沿って操作数が単調に減るわけではない。

.. _hm-interpretation-limits:

解釈と限界
----------

空間群の記号だけでは、どのWyckoff位置をどの元素が占めるか、自由な座標がどの値をとるかまでは決まらない。
上の模型ではTi変位の大きさを変えても、同じ方向の小さな変位なら同じ操作が残る。
実際の結晶には酸素の変位や格子ひずみもある。
`BaTiO₃の構造最適化の計算事例 <https://example.quloud-platform.quemix.com/BaTiO3/geometry-optimization.html>`_ では、正方晶の格子を固定して原子位置を緩和し、TiとOの相対変位を求めている。

数値座標から判定される記号は、どこまでのずれを等価とみなすかという許容差にも依存する。
上の模型でTiを :math:`[001]` 方向に :math:`0.0004` Åだけ動かすと、同じspglibでも
``symprec`` が :math:`10^{-5}` Åでは :math:`P4mm`、:math:`10^{-2}` Åでは :math:`Pm\bar3m` と判定が変わる。
この差は、入力した変位が設定した許容差に対して数値的に識別できるかを表しており、ここでは原子の種類と位置のみを用いている。
なお、磁気モーメントの向きや時間反転を含む磁気空間群は別に扱う必要がある。

関連資料
--------

* :ref:`BaTiO₃の4つの相と分極の向き<batio3-four-phases>`
* :ref:`点群で等価な方向と面<equivalent-directions>`

参考文献
--------

* IUCr, `Hermann–Mauguin symbols <https://dictionary.iucr.org/Hermann-Mauguin_symbols>`_.

.. [IUCrSymmetryElements] IUCr Ad-Hoc Committee on the Nomenclature of Symmetry,
   `Definition of symmetry elements in space groups and point groups <https://www.iucr.org/who-we-are/commissions/commission-on-crystallographic-nomenclature/published-reports/symel>`_,
   *Acta Crystallographica A* **45**, 494–499 (1989).
.. [ITASymbols] Th. Hahn (ed.), *International Tables for Crystallography, Vol. A: Space-Group Symmetry*,
   5th ed., `第2.2.3節 および各空間群の表 <https://it.iucr.org/Ab/>`_.
.. [Togo2024Spglib] A. Togo, K. Shinohara, I. Tanaka, “Spglib: a software library for crystal symmetry search,”
   *Science and Technology of Advanced Materials: Methods* **4**, 2384822 (2024),
   `doi:10.1080/27660400.2024.2384822 <https://doi.org/10.1080/27660400.2024.2384822>`_.
