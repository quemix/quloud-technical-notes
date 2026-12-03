.. _diffraction:

回折とBragg条件
===============

結晶に単色のX線を当てると、特定の方向で多数の単位胞からの散乱波が強く重なり合う。
例えばSiの粉末では、ある角度に鋭いピークが立つ一方で、格子定数から予想される角度の一つにはピークが現れない。
格子の周期性からは、ピークが現れうる位置が分かる。その位置でピークが消える理由は、単位胞内の原子配置による位相差から説明できる。
この記事では、反射が起こりうる幾何条件を逆格子で表す。原子配置による打ち消しは\ :secref:`構造因子と回折強度<structure-factor>`\ で扱う。

**前提知識**: :ref:`逆格子<reciprocal-lattice>`、:ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`、:ref:`格子面とMiller指数<lattice-planes-miller>`、:ref:`指数の共通因子<index-common-factor>`。

**学習目標**:

* 格子点からの散乱振幅を足し合わせ、散乱ベクトルが逆格子ベクトルに一致するLaue条件を導ける。
* Ewald球を用いて入射波と散乱波の向きを幾何学的に結び、Laue条件からBragg角を求められる。
* SiとNaClの反射を例に、格子定数と指数から反射の現れうる角度を求められる。

.. _kinematical-approximation:

弾性散乱と単一散乱の近似
------------------------

波長 :math:`\lambda` の平面波が結晶に入射し、遠方の検出器へ向かって散乱される状況を考える。
入射波と散乱波の波数ベクトルをそれぞれ :math:`\boldsymbol k,\boldsymbol k'` と書く。
弾性散乱では光子のエネルギーが保たれるため、二つの波数ベクトルは同じ長さをもつ。
結晶のどの空間周期を観測しているかを指定する\ **散乱ベクトル**\ は、両者の差として次のように定義される。

.. math::
   :label: diffraction-vector

   |\boldsymbol k|=|\boldsymbol k'|=k=\frac{2\pi}{\lambda},\qquad
   \boldsymbol q=\boldsymbol k'-\boldsymbol k .

位置 :math:`\boldsymbol r` に到達した入射波の位相因子は :math:`e^{i\boldsymbol k\cdot\boldsymbol r}` である。
さらに、位置 :math:`\boldsymbol r` から検出器までの経路が原点からの経路より短くなる分を考慮すると、
散乱波には :math:`e^{-i\boldsymbol k'\cdot\boldsymbol r}` が掛かる。
両者の積をとれば、原点からの散乱波を基準とした位置 :math:`\boldsymbol r` からの位相因子は :math:`e^{-i\boldsymbol q\cdot\boldsymbol r}` になる。

ここで、各原子が入射波を一度だけ散乱し、その散乱波が再び散乱されることなく直接検出器に届くとする近似を\ **運動学的近似**\ と呼ぶ。
この近似のもとでは、各位置からの複素振幅を単純に足し合わせることができる。
一方、散乱された波が結晶内でさらに散乱される場合には、入射波と回折波が結晶中でどのように結合するかまで解く必要がある。

.. _laue-condition:

格子点の位相和とLaue条件
------------------------

同じ単位構造が格子ベクトル :math:`\boldsymbol R` に沿って周期的に並んでいるとき、各格子点からの寄与は、
原点にある単位構造の散乱振幅 :math:`F^-(\boldsymbol q)` に並進の位相因子 :math:`e^{-i\boldsymbol q\cdot\boldsymbol R}` を掛けたものになる。
したがって、結晶全体の散乱振幅 :math:`\mathcal A(\boldsymbol q)` は単位構造の因子と格子和の積に分離できる。

.. math::
   :label: diffraction-lattice-sum

   \mathcal A(\boldsymbol q)=F^-(\boldsymbol q)L(\boldsymbol q),\qquad
   L(\boldsymbol q)=\sum_{\boldsymbol R}e^{-i\boldsymbol q\cdot\boldsymbol R}.

:math:`F^-` の上付きの :math:`-` は、各位置からの位相因子を :math:`e^{-i\boldsymbol q\cdot\boldsymbol r}` の符号でとった振幅であることを示す。

観測される回折強度は振幅の絶対値の2乗に比例するので、

.. math::
   :label: diffraction-intensity

   I(\boldsymbol q)\propto |L(\boldsymbol q)|^2\,|F^-(\boldsymbol q)|^2 .

格子和 :math:`L` は格子だけで決まり、反射が現れうる方向を与える。一方、単位構造の因子 :math:`F^-` は単位構造内の原子の種類と配置で決まり、各反射の強さを与える。
:math:`F^-` の求め方は\ :secref:`構造因子と回折強度<scattering-structure-factor>`\ で扱い、ここでは格子和を調べる。

基本並進ベクトル :math:`\boldsymbol a_j`\ （:math:`j=1,2,3`）の各方向に :math:`N_j` 個の基本胞が並んでいるとする。
格子ベクトルを :math:`\boldsymbol R=\sum_j m_j\boldsymbol a_j` と書くと、格子和 :math:`L(\boldsymbol q)` は3方向の等比級数の積になる。
各方向での隣り合う胞間の位相差を :math:`\phi_j=\boldsymbol q\cdot\boldsymbol a_j` とおけば、

.. math::
   :label: diffraction-geometric-series

   L=\prod_{j=1}^3 \sum_{m=0}^{N_j-1}e^{-im\phi_j},\qquad
   \sum_{m=0}^{N-1} e^{-im\phi}=
   e^{-i(N-1)\phi/2}\frac{\sin(N\phi/2)}{\sin(\phi/2)}.

と書ける。:math:`\phi=2\pi h`\ （:math:`h` は整数）のときは元の和の各項がすべて1になるため、和は :math:`N` に達する。
一方、そこから外れた一定の :math:`\phi` では、右辺の絶対値は :math:`N` によらず :math:`1/|\sin(\phi/2)|` 以下に抑えられる。
したがって、3方向すべてで同位相となるときに限り、格子和は全基本胞数に等しい鋭い極大をとる。
この強め合いの条件が、散乱ベクトルを逆格子上の点に結び付ける\ **Laue条件**\ である。

.. math::
   :label: diffraction-laue

   \boldsymbol q\cdot\boldsymbol a_j=2\pi h_j\quad(h_j\in\mathbb Z)
   \quad\Longleftrightarrow\quad
   \boldsymbol q=\boldsymbol G=\sum_{j=1}^3 h_j\boldsymbol b_j .

ここで右辺への書き換えには、\ :ref:`逆格子の基本並進ベクトル<reciprocal-basis>`\ が
:math:`\boldsymbol a_j\cdot\boldsymbol b_l=2\pi\delta_{jl}` を満たすことを用いた。
なお、有限の大きさの結晶ではピークに有限の幅が生じる。例えば一方向の和で極大に隣り合う最初の零点は
:math:`\phi=2\pi h\pm 2\pi/N` にあり、繰り返しの周期数 :math:`N` が増えるほど強め合う範囲は狭く鋭くなる。

.. _bragg-condition:

逆格子ベクトルの長さとBragg条件
-------------------------------

入射波と散乱波のなす角（散乱角）を :math:`2\theta` と書く。
長さ :math:`k` の2本の波数ベクトル :math:`\boldsymbol k,\boldsymbol k'` と、その先端を結ぶ :math:`\boldsymbol q` は二等辺三角形をつくる。
この三角形の底辺の半分は :math:`k\sin\theta` であるため、散乱ベクトルの長さは

.. math::
   :label: diffraction-q-angle

   |\boldsymbol q|=2k\sin\theta=\frac{4\pi}{\lambda}\sin\theta.

となる。

次に、反射に寄与する平行な\ :ref:`格子面の間隔<lattice-plane-spacing>`\ を :math:`d_{hkl}` とする。
式\ :eq:`interplanar-spacing`\ より、この格子面に垂直な最小の逆格子ベクトルの長さは :math:`2\pi/d_{hkl}` である。
同じ向きの :math:`n` 倍の逆格子ベクトルを選び、その長さを式\ :eq:`diffraction-q-angle`\ に代入すると、\ **Bragg条件**\  [BraggDiffraction1913]_ が得られる。

.. math::
   :label: diffraction-bragg

   \frac{4\pi}{\lambda}\sin\theta=\frac{2\pi n}{d_{hkl}}
   \quad\Longleftrightarrow\quad 2d_{hkl}\sin\theta=n\lambda ,
   \qquad n=1,2,\ldots

実空間の幾何学で見ると、:math:`\theta` は格子面と入射線のなす角に対応する。
隣り合う格子面から同じ方向へ出ていく2本の波の光路差は、入射側と出射側の :math:`d_{hkl}\sin\theta` を合わせて :math:`2d_{hkl}\sin\theta` になる。
この光路差が波長 :math:`\lambda` の整数倍に一致するとき、隣の面からの波も同じ位相で強め合う。

なお、粉末回折表などでは高次反射の次数も指数に含めて書くため、掲載された指数の面間隔に対して常に :math:`n=1` を用いる。
例えば111の2次反射を222と書くと、その面間隔は :math:`d_{222}=d_{111}/2` である。
222の指数を使ったうえでさらに :math:`n=2` を掛けると、次数を二重に数えてしまうため注意が必要である。

.. _ewald-sphere:

Ewald球で反射の方向を読む
-------------------------

弾性散乱とLaue条件が同時に満たされる様子は、逆空間に球を描くことで視覚的に読み取れる。
逆格子の原点を :math:`O` とし、そこから :math:`-\boldsymbol k` だけ離れた点 :math:`C` を中心に半径 :math:`k` の球を描く。
この\ **Ewald球**\ の表面上では、中心 :math:`C` から球面へ向かうどのベクトルも、弾性散乱に必要な長さ :math:`k` をもつ。
:numref:`fig-ewald-section`\ の四角 :math:`H` は球面上に乗った逆格子点を表しており、:math:`C` から :math:`H` へ向かう向きがそのまま散乱波の進行方向になる。

.. figure:: images/ewald_sphere_section.svg
   :name: fig-ewald-section
   :alt: 円の中心Cから逆格子の原点Oへ入射波の矢印、Cから円上の逆格子点Hへ散乱波の矢印が伸びる。OからHへの弦が散乱ベクトルである。
   :width: 520px
   :align: center

   散乱面で切ったEwald球。点は逆格子点、丸は原点、四角は選んだ反射を示す。
   中心からの2本の矢印は入射波と散乱波の波数ベクトルで、なす角は散乱角である。

図において :math:`\overrightarrow{OH}=\overrightarrow{CH}-\overrightarrow{CO}` であるため、弦 :math:`OH` が
式\ :eq:`diffraction-vector`\ の散乱ベクトル :math:`\boldsymbol q` に当たる。
したがって、Ewald球の球面上に逆格子点が乗ったときに限り、弾性散乱とLaue条件が同時に成立する。
単結晶を回すと逆格子が原点 :math:`O` のまわりに回転し、別の逆格子点が次々と球面を横切ることで反射が現れる。
一方、粉末試料では多数の微結晶があらゆる向きをとるため、同じ面間隔の反射が入射方向のまわりに一定の散乱角 :math:`2\theta` で円錐状に現れる。

.. _diffraction-lattice-example:

説明用の事例：SiとNaClの反射角
------------------------------

具体例として、Cu Kα₁線（波長 :math:`1.5405981` Å）を用いたSiとNaClの粉末反射の角度を求める。
立方慣用胞の辺は、Siで :math:`5.430880` Å（SRM 640、屈折補正なし [Hubbard1975Si]_）、NaClで :math:`5.6402` Å（26 °C [Swanson1953Salt]_）とする。
どちらも面心立方（F中心）の格子をもつ。慣用胞の指数 :math:`hkl` のうち逆格子ベクトルを表すのは、\ :secref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で導いたとおり、
:math:`h,k,l` がすべて偶数、またはすべて奇数の組に限られる。100や110はこの条件を満たさないので、反射の候補にならない。

立方慣用胞の基底では計量行列が :math:`g=a^2I` なので、式\ :eq:`interplanar-spacing`\ から面間隔は :math:`d=a/\sqrt{h^2+k^2+l^2}` となる。
下の表の反射角は、この :math:`d` と式\ :eq:`diffraction-bragg`\ から計算した。

.. list-table:: Cu Kα₁線による反射の候補の面間隔と回折角
   :name: tbl-diffraction-angles
   :header-rows: 1

   * - 結晶
     - :math:`hkl`
     - :math:`d` (Å)
     - :math:`2\theta` (°)
   * - Si
     - 111
     - 3.1355
     - 28.443
   * - Si
     - 200
     - 2.7154
     - 32.959
   * - Si
     - 220
     - 1.9201
     - 47.303
   * - NaCl
     - 111
     - 3.2564
     - 27.366
   * - NaCl
     - 200
     - 2.8201
     - 31.703
   * - NaCl
     - 220
     - 1.9941
     - 45.447

Siの111と220の角度は、NBS標準粉末表 [Morris1976Si]_ の28.443°、47.303°と表示桁で一致する。
NaClの格子定数はSiより約4 %大きいので、同じ指数の反射は面間隔が大きく、Siより小さい角度に現れる。

一方、Siの200は、格子が許す指数であるにもかかわらずピークが観測されない。格子和は200でも強め合うので、
消えた理由は単位構造の因子 :math:`F^-` にある。SiとNaClで各反射の強さがどう違うかを含めて、\ :secref:`構造因子と回折強度<sf-silicon-salt-example>`\ で原子配置から説明する。

.. _diffraction-interpretation-limits:

解釈と限界
----------

この記事の反射の条件は、無限に続く周期構造と運動学的近似に基づく。
有限の大きさの結晶では、\ :secref:`Laue条件<laue-condition>`\ の節で見たとおりピークに有限の幅が生じる。

また、厚い完全結晶による強いX線反射や、物質との相互作用が非常に強い電子線回折では、多重散乱によって
運動学的近似の強度から大きくずれることがある。この場合の強度を正確に扱うには、結晶中での入射波と回折波の結合を解く動力学的回折理論が必要になる（Authierの教科書）。
なお、エネルギー移行から素励起を調べる中性子非弾性散乱やRaman散乱、吸収端近傍の吸収構造を調べるXAFSは本稿の範囲外である。

.. _diffraction-related:

関連資料
--------

* :ref:`逆格子ベクトルと並進の位相<reciprocal-lattice-vectors>`
* :ref:`構造因子と回折強度<structure-factor>`

.. _diffraction-references:

参考文献
--------

* IUCr, `Ewald sphere <https://dictionary.iucr.org/Ewald_sphere>`_.
* A\. Authier, *Dynamical Theory of X-Ray Diffraction*, Oxford University Press (2001).

.. [BraggDiffraction1913] W. H. Bragg and W. L. Bragg, “The reflection of X-rays by crystals,”
   *Proceedings of the Royal Society A* **88**, 428–438 (1913), `doi:10.1098/rspa.1913.0040 <https://doi.org/10.1098/rspa.1913.0040>`_.
.. [Hubbard1975Si] C. R. Hubbard, H. E. Swanson and F. A. Mauer, “A silicon powder diffraction standard reference material,”
   *Journal of Applied Crystallography* **8**, 45–48 (1975), `doi:10.1107/S0021889875009508 <https://doi.org/10.1107/S0021889875009508>`_.
.. [Morris1976Si] M. C. Morris et al., `Standard X-ray Diffraction Powder Patterns, Section 13 <https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph25-13.pdf>`_,
   NBS Monograph 25 (1976), “Silicon”.
.. [Swanson1953Salt] H. E. Swanson and R. K. Fuyat, `Standard X-ray Diffraction Powder Patterns, Vol. II <https://www.govinfo.gov/content/pkg/GOVPUB-C13-36f79ebf26030752416fb2300339b5e5/pdf/GOVPUB-C13-36f79ebf26030752416fb2300339b5e5.pdf>`_,
   NBS Circular 539 (1953), “Sodium Chloride”.

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
