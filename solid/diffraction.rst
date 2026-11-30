.. _diffraction:

回折とBragg条件
===============

結晶に単色のX線を当てると、特定の方向で多数の単位胞からの散乱波が強く重なり合う。
例えばSiの粉末では、ある角度に鋭いピークが立つ一方で、格子定数から予想される角度の一つにはピークが現れない。
前者の「どこにピークが現れるか」は格子の周期性から決まり、後者の「なぜピークが消えるか」は単位胞内の原子配置が生む位相差から説明できる。

**前提知識**: :ref:`逆格子<reciprocal-lattice>`、:ref:`格子面とMiller指数<lattice-planes-miller>`、:ref:`指数の共通因子<index-common-factor>`、:ref:`分率座標<coordinates>`。

**学習目標**:

* 格子点からの散乱振幅を足し合わせ、散乱ベクトルが逆格子ベクトルに一致するLaue条件を導ける。
* Ewald球を用いて入射波と散乱波の向きを幾何学的に結び、Laue条件からBragg角を求められる。
* SiとNaClの反射を例に、反射の位置・消滅・強度の違いを説明できる。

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
さらに、位置 :math:`\boldsymbol r` から検出器までの道のりが原点からの道のりより短くなる分を考慮すると、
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

基本並進ベクトル :math:`\boldsymbol a_j`\ （:math:`j=1,2,3`）の各方向に :math:`N_j` 個の基本胞が並んでいるとする。
格子ベクトルを :math:`\boldsymbol R=\sum_j m_j\boldsymbol a_j` と書くと、格子和 :math:`L(\boldsymbol q)` は3方向の等比級数の積になる。
各方向での隣り合う胞間の位相差を :math:`u_j=\boldsymbol q\cdot\boldsymbol a_j` とおけば、

.. math::
   :label: diffraction-geometric-series

   L=\prod_{j=1}^3 \sum_{m=0}^{N_j-1}e^{-imu_j},\qquad
   \sum_{m=0}^{N-1} e^{-imu}=
   e^{-i(N-1)u/2}\frac{\sin(Nu/2)}{\sin(u/2)}.

と書ける。:math:`u=2\pi h`\ （:math:`h` は整数）のときは元の和の各項がすべて1になるため、和は :math:`N` に達する。
一方、そこから外れた一定の :math:`u` では右辺の絶対値は :math:`1/|\sin(u/2)|` 以下に抑えられる。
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
:math:`u=2\pi h\pm 2\pi/N` にあり、繰り返しの周期数 :math:`N` が増えるほど強め合う範囲は狭く鋭くなる。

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

なお、粉末回折表などでは高次反射の次数も指数に含めて表記し、掲載された指数の面間隔に対して常に :math:`n=1` を用いる。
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
単結晶を回転させると逆格子が原点 :math:`O` のまわりに回転し、別の逆格子点が次々と球面を横切ることで反射が現れる。
一方、粉末試料では多数の微結晶があらゆる向きをとるため、同じ面間隔をもつ反射が入射方向のまわりに一定の散乱角 :math:`2\theta` で円錐状に分布する。

.. _atomic-scattering-factor:

原子散乱因子と反射強度
----------------------

非共鳴のX線回折では、一つの原子内に広がって分布する電子からの散乱波も、互いに位相をもって重なり合う。
原子の中心から測った電子数密度を :math:`\rho_j(\boldsymbol r)` とすると、電子1個の散乱振幅を単位とした\ **原子散乱因子**\ はそのフーリエ変換で与えられる。

.. math::
   :label: diffraction-form-factor

   f_j(\boldsymbol q)=\int \rho_j(\boldsymbol r)e^{-i\boldsymbol q\cdot\boldsymbol r}
   \,d^3r,\qquad f_j(\boldsymbol 0)=\int\rho_j(\boldsymbol r)\,d^3r .

前方散乱（:math:`\boldsymbol q=\boldsymbol 0`）では原子内のすべての電子からの波が同位相で足し合わされるため、原子散乱因子はその原子の電子数に等しい。
散乱角が大きくなるにつれて原子内の異なる位置からの波が打ち消し合うため、通常は :math:`|\boldsymbol q|` の増加とともに振幅が減少する。
なお、中性子の核散乱では電子密度の代わりに原子核の散乱長が振幅を決める。核の散乱長は同位体に依存し、通常の熱中性子回折では角度依存性が小さい。

各原子の中心位置 :math:`\boldsymbol r_j` による位相まで含めて単位胞内で足し合わせると、単位胞の散乱振幅は
:math:`F^-=\sum_j f_j e^{-i\boldsymbol q\cdot\boldsymbol r_j}` となる。
球対称の独立原子を仮定し異常分散を無視すれば :math:`f_j` は実数であり、正の位相規約を用いる\ :ref:`構造因子<scattering-structure-factor>` :math:`F_{hkl}` は、反射位置において :math:`F^-` の複素共役に等しい。
観測される回折強度は振幅の絶対値の2乗に比例するため、どちらの位相規約をとっても強度は同じ値になる。

.. math::
   :label: diffraction-intensity

   I(\boldsymbol q)\propto |L(\boldsymbol q)|^2\,|F^-(\boldsymbol q)|^2 .

このように、同じ格子であっても単位胞内の原子配置を変えると反射強度が大きく変化する。
ただし、回折強度（振幅の2乗）だけを測っても構造因子の位相情報は直接得られない。この制約を\ **位相問題**\ と呼ぶ。

説明用の事例：SiとNaClの粉末反射
--------------------------------

具体例として、Cu Kα₁線（波長 :math:`1.5405981` Å）を用いたSiとNaClの粉末反射を比較する。
立方慣用胞の辺は、Siで :math:`5.430880` Å（SRM 640、屈折補正なし [Hubbard1975Si]_）、NaClで :math:`5.6402` Å（26 °C [Swanson1953Salt]_）とする。
どちらも面心立方（F中心）の格子をもつため、格子が許す指数は :math:`h,k,l` がすべて偶数、またはすべて奇数の組に限られる。

下の表の反射角は :math:`d=a/\sqrt{h^2+k^2+l^2}` と式\ :eq:`diffraction-bragg`\ から計算した。
最終列には一つの反射に対する構造因子の2乗を示している。
なお、実際の粉末回折で観測されるピーク強度には、等価な反射の多重度、偏光因子、測定幾何、熱振動などの影響も加わるが、表にはこれらの補正を含めていない。

.. list-table:: Cu Kα₁線による反射の候補角と立方慣用胞あたりの構造因子の2乗（電子数を単位にした振幅の2乗）
   :header-rows: 1

   * - 結晶
     - :math:`hkl`
     - :math:`d` (Å)
     - :math:`2\theta` (°)
     - :math:`|F_{hkl}|^2`
   * - Si
     - 111
     - 3.1355
     - 28.443
     - 3552.2
   * - Si
     - 200
     - 2.7154
     - 32.959（消滅）
     - 0
   * - Si
     - 220
     - 1.9201
     - 47.303
     - 4864.1
   * - NaCl
     - 111
     - 3.2564
     - 27.366
     - 342.0
   * - NaCl
     - 200
     - 2.8201
     - 31.703
     - 7344.3
   * - NaCl
     - 220
     - 1.9941
     - 45.447
     - 5301.0

**Siの反射と200の消滅**:
表の111と220の角度は、NBS標準粉末表 [Morris1976Si]_ の28.443°、47.303°と表示桁で一致する。
一方、200はF中心の格子としては許される指数であるにもかかわらず、ピークは観測されない。
ダイヤモンド構造では、各F格子点に :math:`(0,0,0)` と :math:`(1/4,1/4,1/4)` の位置を占める等価な2個のSi原子が付随する。
F中心が許す指数では4つの格子点からの波が強め合うため、慣用胞の構造因子は

.. math::
   :label: diffraction-diamond

   F_{hkl}=4f_{\rm Si}\left[1+e^{2\pi i(h+k+l)/4}\right].

となる。200では :math:`h+k+l=2` となり、2つの原子からの波の位相差が :math:`\pi` となって完全に打ち消し合う。
これは、空間群 :math:`Fd\bar3m` の :math:`d` 映進面による\ :ref:`系統消滅<systematic-absences>`\ の例でもある。
例えば :math:`(001)` に平行な映進面の面内並進の :math:`x` 成分は :math:`1/4` であり、:math:`h00` 反射の位相を :math:`2\pi h/4` だけずらす。
対称操作によって結晶は自分自身に重なるため、この位相因子が1になる :math:`h=4m`\ （:math:`m` は整数）の反射だけが残る。

**NaClの反射と強度の差**:
NaClでは、各格子点に :math:`(0,0,0)` のNaと :math:`(1/2,1/2,1/2)` のClが付随し、両者の位相因子は :math:`(-1)^{h+k+l}` になる。
そのため、111ではNaとClの散乱振幅が逆位相で引き算されるのに対し、200では同位相で足し算される。

.. math::
   :label: diffraction-salt

   F_{111}=4(f_{\rm Na}-f_{\rm Cl}),\qquad F_{200}=4(f_{\rm Na}+f_{\rm Cl}).

表の値は国際表の係数 [ITCFormFactors]_ を用い、:math:`s=\sin\theta/\lambda=1/(2d)` を
:math:`f(s)=\sum_{i=1}^4 a_i\exp(-b_i s^2)+c` に代入して計算した。
Siは中性原子、NaとClはそれぞれ1価の陽イオンと陰イオンとして散乱因子を求めている。
NaとClの散乱因子は111で8.983と13.607、200で8.683と12.742となり、差が現れる111の :math:`|F|^2` は200の約4.7 %にとどまる。

.. _diffraction-interpretation-limits:

解釈と限界
----------

Bragg反射が直接反映しているのは、空間と時間について平均した\ :ref:`平均構造<fe-local-average>`\ である。
原子の熱振動による変位を :math:`\boldsymbol u_j` とし、平均ゼロのガウス分布に従うと仮定すると、
各原子の平均散乱振幅にはDebye–Waller因子 :math:`\exp[-\langle(\boldsymbol q\cdot\boldsymbol u_j)^2\rangle/2]` が掛かる。
散乱角が大きい（:math:`|\boldsymbol q|` が大きい）反射ほど同じ変位が大きな位相差を生むため、Bragg強度はより強く減衰する。

.. _diffuse-scattering:

一方、規則的に繰り返す平均構造からのずれも散乱強度に寄与する。瞬間の散乱振幅を :math:`\mathcal A` と書くと、
平均強度は次の二つの項に分解できる。

.. math::
   :label: diffraction-diffuse

   \langle|\mathcal A|^2\rangle
   =|\langle\mathcal A\rangle|^2
    +\langle|\mathcal A-\langle\mathcal A\rangle|^2\rangle .

第1項は平均の周期構造から生じるBragg反射を表す。第2項には原子変位や占有の揺らぎの空間相関が現れ、
逆格子点の間にも広がる\ **散漫散乱**\ を生じる。熱散漫散乱まで含めてこの式で比較する場合は、
散乱のエネルギー移行を積分して扱う（先のEwald球は弾性散乱に対する作図である）。

また、厚い完全結晶による強いX線反射や、物質との相互作用が非常に強い電子線回折では、多重散乱によって
運動学的近似の強度から大きくずれることがある。この場合の強度を正確に扱うには、結晶中での入射波と回折波の結合を解く動力学的回折理論が必要になる（Authierの教科書）。
なお、エネルギー移行から素励起を調べる中性子非弾性散乱やRaman散乱、吸収端近傍の吸収構造を調べるXAFSは本稿の範囲外である。

関連資料
--------

* :ref:`逆格子ベクトルと並進の位相<reciprocal-lattice-vectors>`
* :ref:`構造因子と反射条件<structure-factor>`

参考文献
--------

* IUCr, `Ewald sphere <https://dictionary.iucr.org/Ewald_sphere>`_ および `Zonal reflection conditions <https://dictionary.iucr.org/Zonal_reflection_conditions>`_.
* A\. Authier, *Dynamical Theory of X-Ray Diffraction*, Oxford University Press (2001).

.. [BraggDiffraction1913] W. H. Bragg and W. L. Bragg, “The reflection of X-rays by crystals,”
   *Proceedings of the Royal Society A* **88**, 428–438 (1913), `doi:10.1098/rspa.1913.0040 <https://doi.org/10.1098/rspa.1913.0040>`_.
.. [Hubbard1975Si] C. R. Hubbard, H. E. Swanson and F. A. Mauer, “A silicon powder diffraction standard reference material,”
   *Journal of Applied Crystallography* **8**, 45–48 (1975), `doi:10.1107/S0021889875009508 <https://doi.org/10.1107/S0021889875009508>`_.
.. [Morris1976Si] M. C. Morris et al., `Standard X-ray Diffraction Powder Patterns, Section 13 <https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph25-13.pdf>`_,
   NBS Monograph 25 (1976), “Silicon”.
.. [Swanson1953Salt] H. E. Swanson and R. K. Fuyat, `Standard X-ray Diffraction Powder Patterns, Vol. II <https://www.govinfo.gov/content/pkg/GOVPUB-C13-36f79ebf26030752416fb2300339b5e5/pdf/GOVPUB-C13-36f79ebf26030752416fb2300339b5e5.pdf>`_,
   NBS Circular 539 (1953), “Sodium Chloride”.
.. [ITCFormFactors] A. J. C. Wilson (ed.), *International Tables for Crystallography, Vol. C* (1992),
   Table 6.1.1.4. `IUCrによる係数の定義 <https://dictionary.iucr.org/Cromer%E2%80%93Mann_coefficients>`_.
