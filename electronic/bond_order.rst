.. _bond_order:

結合次数
========

**結合次数** は、原子間の化学結合の程度を表す指標である。化学結合の基本的な
分類では、単結合、二重結合、三重結合にそれぞれ1、2、3を対応させる。電子状態
計算から評価した結合次数は整数とは限らず、その定義も複数ある。本稿では、
分子軌道の電子数による定義から出発し、密度行列の非対角要素による定義
（Coulson結合次数）とそのエネルギー上の意味、Wiberg・Mayerの結合指数との関係を
式で追う。

**前提知識**: :ref:`タイト・バインディング近似<tightbinding>`、:ref:`開放端の鎖の固有状態<fc-standing-waves>`、
:ref:`Löwdin解析<lowdin>` の密度行列。

**学習目標**:

* 結合性・反結合性軌道の電子数から結合次数を求める。
* 等価な2原子の模型で、密度行列の非対角要素が、軌道の電子数から求めた結合次数に一致する理由を説明する。
* 1本の結合のホッピングをわずかに変えたとき、模型の全エネルギーの変化を結合次数から求める。
* 一様な半充填鎖の結合次数 :math:`2/\pi` を導き、有限鎖の中央に残る結合の強弱を、鎖の長さへの依存性から読み解く。
* Wiberg・Mayer結合指数との関係と、指標の限界を説明する。

分子軌道の電子数による定義
--------------------------

二原子分子では、2つの原子軌道から結合性軌道と反結合性軌道ができる。それぞれに
入る電子数を :math:`N_{\mathrm{bonding}}`、:math:`N_{\mathrm{antibonding}}` とすると、

.. math::
   :label: bo-mo

   b=\frac{N_{\mathrm{bonding}}-N_{\mathrm{antibonding}}}{2}

を結合次数とする。電子対1組が1本の結合に対応するように2で割っている。例えば
水素分子の基底状態では、結合性軌道に電子が2個入り、反結合性軌道は空なので
:math:`b=1` である。He\ :sub:`2`\ では両方に2個ずつ入るので :math:`b=0` となり、
安定な結合をつくらないことと対応する。

この定義を使えるのは、分子軌道を結合性軌道と反結合性軌道に明確に分けられる、簡単な二原子分子などである。
多原子系や周期系へ一般化するには、軌道の分類ではなく原子間の密度行列要素を用いる。

密度行列による定義（Coulson結合次数）
--------------------------------------

各原子に1つずつ直交した軌道 :math:`|r\rangle` を置き、分子軌道を
:math:`\psi_i=\sum_r c_{ri}|r\rangle`\ （係数は実数）と展開する。Coulsonは
π電子系に対して、原子 :math:`r` と :math:`s` の間の結合次数を

.. math::
   :label: bo-coulson

   p_{rs}=\sum_i n_i\,c_{ri}\,c_{si}

と定義した [Coulson1939]_。ここで :math:`n_i` は軌道 :math:`i` の占有数である。
異なる原子の軌道係数の積を占有数で重み付けしたこの和は、直交基底での密度行列の非対角要素 :math:`P_{rs}` そのものである。

等価な2原子では、結合性軌道と反結合性軌道の係数をそれぞれ :math:`(1,1)/\sqrt2` と :math:`(1,-1)/\sqrt2` に取れる。
2つの係数の積は結合性軌道で正、反結合性軌道で負なので、

.. math::

   \begin{aligned}
   p_{12}&=N_{\mathrm{bonding}}\cdot\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}
   +N_{\mathrm{antibonding}}\cdot\frac{1}{\sqrt2}\cdot\left(-\frac{1}{\sqrt2}\right)\\
   &=\frac{N_{\mathrm{bonding}}-N_{\mathrm{antibonding}}}{2}
   \end{aligned}

となり、電子数による定義\ :eq:`bo-mo`\ に一致する。Coulson結合次数では、同じように原子対を指定し、
結合次数を増やす寄与と減らす寄与をすべての占有軌道について足し合わせる。

基底関数が直交していない第一原理計算では、基底を\ :ref:`Löwdin直交化<lowdin>`\ してから密度行列を書き直す方法がある。
元の基底での密度行列を :math:`D`、重なり行列を :math:`S` とすると、直交化した基底での密度行列は :math:`P^{\mathrm L}=S^{1/2}DS^{1/2}` である。
1原子1基底関数の場合、隣接原子 :math:`i`、:math:`i+1` の間の量

.. math::
   :label: bo-lowdin

   B_i=P^{\mathrm L}_{i,i+1}

はCoulson結合次数を非直交基底に拡張したものと見なせる。:math:`B_i` の符号は
基底関数の位相の取り方に依存するので、比較するときは位相を揃えておく。

ホッピングと結合次数の関係
--------------------------

1本の結合を通るホッピングを変えると、鎖全体のエネルギーはどれだけ変わるだろうか。
電子間相互作用を含まないタイト・バインディング模型で、ハミルトニアンの行列要素を :math:`h_{rs}` とすると、電子の全エネルギーは

.. math::

   E=\sum_i n_i\langle\psi_i|\hat H|\psi_i\rangle
   =\sum_i n_i\sum_{rs}c_{ri}h_{rs}c_{si}
   =\sum_{rs}h_{rs}P_{rs}

と密度行列で書ける。最近接原子の間だけでホッピングする1次元鎖を考え、オンサイトエネルギーを :math:`\varepsilon_0`、
隣接原子間の行列要素を :math:`h_{i,i+1}=h_{i+1,i}=-t_i` とする。和の中でこの結合は両向きに1回ずつ現れ、
実対称な密度行列ではどちらも :math:`P_{i,i+1}=B_i` を掛けるので、

.. math::
   :label: bo-energy

   E=\varepsilon_0\sum_rP_{rr}-2\sum_it_i\,B_i

となる。占有数を固定してホッピング :math:`t_i` を少し変えるとき、
Hellmann–Feynmanの定理により固有ベクトルの変化はエネルギーの1次の変化に寄与しない。
したがって

.. math::

   \frac{\partial E}{\partial t_i}=-2B_i

である。結合次数が大きい結合ほど、ホッピングを強めたときにエネルギーが大きく下がる。
この意味で、:math:`B_i` は各結合が全エネルギーに寄与する重みを表す。

一様鎖の結合次数と端による交替
------------------------------

ホッピングがどの結合でも等しい半充填の鎖で、まず端のない場合の結合次数を求める。
原子数 :math:`N`、原子間隔 :math:`a` の周期鎖では、波数 :math:`k` の固有状態の原子 :math:`n` での係数は
:math:`c_n(k)=e^{ikna}/\sqrt N` である。係数が複素数なので、\ :eq:`bo-coulson`\ の積の片方に複素共役を取り、
:math:`P_{rs}=\sum_i n_i\,c_{ri}\,c_{si}^*` とする。係数が実数なら元の式に戻る。

無限鎖の極限では波数の和を積分に置き換えられる。半充填で占有される範囲は :math:`|k|<\pi/(2a)` である。
:math:`\theta=ka` とおくと :math:`\theta` の刻みは :math:`2\pi/N` なので、:math:`m` サイト離れた原子間の密度行列要素は

.. math::

   P_{n,n+m}=2\sum_{|k|<\pi/2a}\frac{e^{-ikma}}{N}
   =\frac{2}{2\pi}\int_{-\pi/2}^{\pi/2}e^{-im\theta}\,d\theta
   =\frac{2\sin(m\pi/2)}{m\pi}

となる。先頭の2はスピンの縮重度である。隣接原子間（:math:`m=1`）では

.. math::
   :label: bo-uniform

   B=\frac{2}{\pi}\approx0.637

を得る。:math:`B` は1より小さい。1原子1電子の鎖では、各原子の電子が左右の
両隣と結合を分け合い、さらに遠い原子との相関（:math:`m=3,5,\ldots`）にも分配される
ためである。偶数の :math:`m\ne0` では :math:`P_{n,n+m}=0` となる。
最近接の結合次数 :math:`B=2/\pi` はホッピング :math:`t` の大きさによらない。一様な鎖では :math:`t` の大きさを変えても固有ベクトルが変わらないからである。

両端が開いた有限鎖では、固有状態は定在波になる。原子数 :math:`N` が偶数の半充填鎖では、下から :math:`N/2` 個の軌道に電子が2個ずつ入る。
:secref:`開放端の鎖<fc-standing-waves>`\ で求めた軌道 :math:`j` の原子 :math:`i` での係数 :math:`\phi_j(i)=\sqrt{2/(N+1)}\sin\bigl(ij\pi/(N+1)\bigr)` を使って

.. math::
   :label: bo-open-chain

   B_i=2\sum_{j=1}^{N/2}\phi_j(i)\,\phi_j(i+1)

を計算する。ホッピングが一様でも端の影響で :math:`B_i` は1本おきに強弱を繰り返し、その振幅は鎖の中央に向かって小さくなる。

端から離れた中央でどれだけ交替が残るかを測るため、中央の8本の結合を1本おきに2組に分ける。両組の平均値の差の絶対値の半分が交替振幅である。
式\ :eq:`bo-open-chain`\ から求めた交替振幅は :math:`N=16,32,64` でそれぞれ約0.065、0.031、0.015で、おおむね :math:`1/N` で減少する。
:math:`N\to\infty` で交替が消えると、中央の各結合の :math:`B_i` は一様な値\ :eq:`bo-uniform`\ に近づく。

価数の和則
----------

閉殻の単一行列式では、正規直交基底での密度行列が :math:`P^2=2P` を満たす
（:secref:`Löwdin解析<lowdin>` で見たように :math:`P/2` は射影である）。
ここでは行列要素を実数とする。:math:`P_{rs}=P_{sr}` を使って :math:`(r,r)` 成分を書き出すと

.. math::

   \sum_sP_{rs}^2=2P_{rr}

となる。1原子1軌道で :math:`P_{rr}=1` のとき、左辺から原子 :math:`r` 自身の項 :math:`P_{rr}^2` を引くと、

.. math::
   :label: bo-valence

   \sum_{s\ne r}P_{rs}^2=1

を得る。各原子が他の原子と結合に使える総量は一定であり、それが相手の原子に
分配されることを表す。水素分子では :math:`P_{12}^2=1` で1本の単結合になる。
一様な無限鎖では、最近接の2本で :math:`2(2/\pi)^2\approx0.81`、残りは遠い原子との
:math:`m=3,5,\ldots` の項が担う。正の奇数 :math:`m` ごとに左右の2原子を数えると、:math:`\sum_{m\,\mathrm{odd}}8/(m\pi)^2=1` となり、和則を満たす。

Wiberg結合指数とMayer結合次数
-----------------------------

正規直交基底での実密度行列を使い、原子 :math:`A` と :math:`B` の間の結合指数を

.. math::
   :label: bo-wiberg

   W_{AB}=\sum_{\mu\in A}\sum_{\nu\in B}P_{\mu\nu}^2

と定義したものが **Wiberg結合指数** である [Wiberg1968]_。1原子1軌道では
:math:`W_{i,i+1}=B_i^2` となる。2乗しているので位相の取り方に依存せず、1原子に
複数の基底関数がある場合も原子の組ごとにまとめられる。:eq:`bo-valence` は、
Wiberg指数の和が原子の価数になるという関係の特別な場合である。

Mayerは、非直交基底のまま使える形として、閉殻では

.. math::

   B^{\mathrm{Mayer}}_{AB}=\sum_{\mu\in A}\sum_{\nu\in B}(DS)_{\mu\nu}(DS)_{\nu\mu}

を提案した [Mayer1983]_。直交基底（:math:`S=I`）ではWiberg指数に一致する。
スピン分極した系では、スピンごとの密度行列を使った

.. math::

   B^{\mathrm{Mayer}}_{AB}=2\sum_{\mu\in A}\sum_{\nu\in B}
   \left[(D^\alpha S)_{\mu\nu}(D^\alpha S)_{\nu\mu}
   +(D^\beta S)_{\mu\nu}(D^\beta S)_{\nu\mu}\right]

が使われ、閉殻（:math:`D^\alpha=D^\beta=D/2`）では上の式に戻る。

Coulson型の :math:`B_i` は密度行列要素そのもので、Wiberg指数は要素の2乗を、Mayer結合次数は重なりを含む行列要素の積を足した量である。
同じ結合でもこれらの指標の値は一般に異なるため、計算間で値を比較するには定義と計算条件をそろえる必要がある。

説明用の事例：水素原子鎖
------------------------

`水素原子を並べると電子バンドは生まれるのか <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`_
では、STO-3G基底（水素1原子あたり1個の基底関数）で計算した有限水素原子鎖
（原子間隔1.8 Å、Psi4 1.10）について、\ :eq:`bo-lowdin`\ の :math:`B_i` を鎖に沿って比べている。
交替が端の影響でどこまで説明できるかを見るため、表では一様な最近接タイト・バインディング（TB）模型とRKS-PBE、RHFを比較する。
模型の値は\ :eq:`bo-open-chain`\ から、RKS-PBEとRHFの値は例題の再現用データから求めた。

.. list-table:: 鎖の中央で隣り合う2本の結合次数 :math:`B_i`\ （大きい値 / 小さい値）。括弧内は中央8本から求めた交替振幅。
   :header-rows: 1
   :widths: 16 28 28 28

   * - 原子数 :math:`N`
     - 一様TB模型
     - RKS-PBE
     - RHF
   * - 16
     - 0.697 / 0.579（0.065）
     - 0.696 / 0.581（0.063）
     - 0.865 / 0.375（0.247）
   * - 32
     - 0.667 / 0.607（0.031）
     - 0.666 / 0.608（0.030）
     - 0.862 / 0.378（0.242）
   * - 64
     - 0.652 / 0.621（0.015）
     - 0.651 / 0.622（0.015）
     - 0.862 / 0.378（0.242）

RKS-PBEでは、鎖を長くするほど中央での交替が小さくなる。中央の2本の値はホッピングを調整せずに求めた一様TB模型の値と小数点以下2〜3桁まで一致し、
中央8本の平均は小数第3位までで0.637と、無限鎖の値\ :eq:`bo-uniform`\ に一致する。したがって、RKS-PBEで見える交替は有限鎖の端の効果として理解できる。

RHFでは、16原子から64原子に増やしても中央の交替振幅がほとんど変わらない。端の効果では説明できない結合の強弱、すなわち\ :ref:`結合次数波（BOW）<peierls-bond-order-wave>`\ が鎖の中央に残っている。

スピン非制限計算（:math:`N=32`）では、スピン和の密度行列から求めた :math:`B_i` はほぼ一様になる。
値はUHFで0.312、UKS-PBEで0.531で、どちらもスピン制限計算の平均値より小さい。
α電子とβ電子が1つおきの原子に分かれて局在すると、隣接原子間で同じスピンの電子を共有する度合いが下がり、スピン和の密度行列の非対角要素も小さくなるためである。

解釈と限界
----------

結合次数は観測量ではなく、定義と基底関数に依存する指標である。結合エネルギーや
結合の長さとは異なる量であり、相関はあっても一対一には対応しない。
:eq:`bo-energy` のようなエネルギーとの関係は、電子間相互作用のない模型で成り立つ
ものであり、自己無撞着な平均場計算や相関のある計算では、そのままの形では成り立たない。

非直交基底での結合次数は、直交化や分割の方法によって値が変わる。1原子に多くの
基底関数がある場合や、広がった基底関数を使う場合は特に注意する。

関連資料
--------

* :ref:`lowdin`
* :ref:`projected-dos`
* :ref:`tightbinding`
* :ref:`spin_restriction`
* `水素原子を並べると電子バンドは生まれるのか <https://example.quloud-platform.quemix.com/hydrogen_chain/band_formation.html>`_

参考文献
--------

* `ORCA Manual: Population Analysis <https://orca-manual.mpi-muelheim.mpg.de/contents/spectroscopyproperties/population.html>`_

.. [Coulson1939] C. A. Coulson, “The electronic structure of some polyenes and
   aromatic molecules. VII. Bonds of fractional order by the molecular orbital method,”
   *Proceedings of the Royal Society of London A* **169**, 413–428 (1939),
   `doi:10.1098/rspa.1939.0006 <https://doi.org/10.1098/rspa.1939.0006>`_.
.. [Wiberg1968] K. B. Wiberg, “Application of the Pople-Santry-Segal CNDO method to the
   cyclopropylcarbinyl and cyclobutyl cation and to bicyclobutane,”
   *Tetrahedron* **24**, 1083–1096 (1968),
   `doi:10.1016/0040-4020(68)88057-3 <https://doi.org/10.1016/0040-4020(68)88057-3>`_.
.. [Mayer1983] I. Mayer, “Charge, bond order and valence in the ab initio SCF theory,”
   *Chemical Physics Letters* **97**, 270–274 (1983),
   `doi:10.1016/0009-2614(83)80005-0 <https://doi.org/10.1016/0009-2614(83)80005-0>`_.
