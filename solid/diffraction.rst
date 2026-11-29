.. _diffraction:

回折とBragg条件
===============

結晶に単色のX線を当てると、特定の方向で多数の単位胞からの散乱波が強め合う。
Siの粉末ではある角度に鋭いピークが立つ一方、格子定数から予想した角度の一つにはピークが現れない。
前者の位置は格子の周期から、後者の消滅は胞内の原子から出る波の位相から説明できる。

**前提知識**: :ref:`逆格子<reciprocal-lattice>`、:ref:`格子面とMiller指数<lattice-planes-miller>`、:ref:`指数の共通因子<index-common-factor>`、:ref:`分率座標<coordinates>`。

**学習目標**:

* 格子点からの振幅を足し、散乱ベクトルが逆格子ベクトルに一致するLaue条件を導く。
* Ewald球で入射波と散乱波の向きを結び、Laue条件からBragg角を求める。
* SiとNaClの反射を例に、反射の位置、消滅、強度の差を説明する。

.. _kinematical-approximation:

弾性散乱と単一散乱の近似
------------------------

波長 :math:`\lambda` の平面波が結晶に入り、遠方の検出器へ出ていくとする。
入射波と散乱波の波数ベクトルを :math:`\boldsymbol k,\boldsymbol k'` と書く。
弾性散乱では光子のエネルギーが保たれるので、二つの波数ベクトルは同じ長さをもつ。
結晶のどの周期を観測するかを指定する **散乱ベクトル** は両者の差である。

.. math::
   :label: diffraction-vector

   |\boldsymbol k|=|\boldsymbol k'|=k=\frac{2\pi}{\lambda},\qquad
   \boldsymbol q=\boldsymbol k'-\boldsymbol k .

位置 :math:`\boldsymbol r` での入射波の位相因子は :math:`e^{i\boldsymbol k\cdot\boldsymbol r}` である。
その位置から検出器までの道のりが原点からの道のりより短くなる分を含めると、
散乱波には :math:`e^{-i\boldsymbol k'\cdot\boldsymbol r}` が掛かる。
積を取れば、原点からの波に対する位相因子は :math:`e^{-i\boldsymbol q\cdot\boldsymbol r}` になる。

各原子が入射波を一度だけ散乱し、その波が直接検出器に届くとするのが **運動学的近似** である。
この近似では各位置からの複素振幅をそのまま足せる。散乱された波が結晶内で再び散乱される場合には、
入射波と回折波が結晶中でどう結合するかまで解く必要がある。

.. _laue-condition:

格子点の位相和とLaue条件
------------------------

同じ単位構造が格子ベクトル :math:`\boldsymbol R` で繰り返すと、各格子点の寄与は
原点の単位構造の振幅 :math:`F^-(\boldsymbol q)` に並進の位相を掛けたものになる。
結晶全体の振幅 :math:`\mathcal A` は積に分かれる。

.. math::
   :label: diffraction-lattice-sum

   \mathcal A(\boldsymbol q)=F^-(\boldsymbol q)L(\boldsymbol q),\qquad
   L(\boldsymbol q)=\sum_{\boldsymbol R}e^{-i\boldsymbol q\cdot\boldsymbol R}.

基本並進ベクトル :math:`\boldsymbol a_j` の各方向に :math:`N_j` 個の基本胞が並ぶとする。
:math:`\boldsymbol R=\sum_j m_j\boldsymbol a_j` と書くと、格子和は3方向の等比級数の積になる。
一方向での位相差を :math:`u_j=\boldsymbol q\cdot\boldsymbol a_j` とすると、

.. math::
   :label: diffraction-geometric-series

   L=\prod_{j=1}^3 \sum_{m=0}^{N_j-1}e^{-imu_j},\qquad
   \sum_{m=0}^{N-1} e^{-imu}=
   e^{-i(N-1)u/2}\frac{\sin(Nu/2)}{\sin(u/2)} .

:math:`u=2\pi h`\ （:math:`h` は整数）では、元の和の各項は1で和は :math:`N` になる。
そこから外れた一定の :math:`u` では、右辺の絶対値は :math:`1/|\sin(u/2)|` 以下である。
3方向とも同位相になるときに格子和は全基本胞数に達する。
この条件が、散乱ベクトルを逆格子上の点に結び付ける **Laue条件** である。

.. math::
   :label: diffraction-laue

   \boldsymbol q\cdot\boldsymbol a_j=2\pi h_j\quad(h_j\in\mathbb Z)
   \quad\Longleftrightarrow\quad
   \boldsymbol q=\boldsymbol G=\sum_{j=1}^3 h_j\boldsymbol b_j .

右辺では\ :ref:`逆格子の基本並進ベクトル<reciprocal-basis>`\ が
:math:`\boldsymbol a_j\cdot\boldsymbol b_l=2\pi\delta_{jl}` を満たすことを使った。
有限結晶ではピークに幅がある。例えば一方向の和で極大に隣り合う最初の零点は
:math:`u=2\pi h\pm 2\pi/N` にある。周期の数が増えるほど、強め合う範囲は狭くなる。

.. _bragg-condition:

逆格子ベクトルの長さとBragg条件
-------------------------------

入射波と散乱波のなす角を :math:`2\theta` と書く。
長さ :math:`k` の二辺と、その先端を結ぶ :math:`\boldsymbol q` は二等辺三角形を作る。
弦の半分の長さは :math:`k\sin\theta` だから、

.. math::
   :label: diffraction-q-angle

   |\boldsymbol q|=2k\sin\theta=\frac{4\pi}{\lambda}\sin\theta .

反射に寄与する平行な\ :ref:`格子面の間隔<lattice-plane-spacing>`\ を :math:`d_{hkl}` とする。
式\ :eq:`interplanar-spacing`\ より、面に垂直な基本の逆格子ベクトルの長さは :math:`2\pi/d_{hkl}` である。
同じ方向の :math:`n` 倍の逆格子ベクトルを選び、その長さを式\ :eq:`diffraction-q-angle`\ に代入すると
**Bragg条件** [BraggDiffraction1913]_ が得られる。

.. math::
   :label: diffraction-bragg

   \frac{4\pi}{\lambda}\sin\theta=\frac{2\pi n}{d_{hkl}}
   \quad\Longleftrightarrow\quad 2d_{hkl}\sin\theta=n\lambda ,
   \qquad n=1,2,\ldots

実空間では :math:`\theta` は格子面と入射線との角度である。隣り合う面から同じ方向へ出る2本の波の
光路差は、入射側と出射側の :math:`d_{hkl}\sin\theta` を合わせて :math:`2d_{hkl}\sin\theta` になる。
この差が波長の整数倍ならば、隣の面からの波も同じ位相で到達する。

粉末回折表では高次反射も指数に含めて表し、掲載した指数の面間隔に :math:`n=1` を使う。
例えば111の2次を222と書くと :math:`d_{222}=d_{111}/2` である。222の指数を使ったうえで
さらに :math:`n=2` とすると、次数を二重に数える。

.. _ewald-sphere:

Ewald球で反射の方向を読む
-------------------------

逆格子の原点を :math:`O` とし、そこから :math:`-\boldsymbol k` だけ離れた点 :math:`C` を中心に、
半径 :math:`k` の球を描く。この **Ewald球** の表面では、:math:`C` から出るどのベクトルも
弾性散乱に必要な長さ :math:`k` をもつ。\ :numref:`fig-ewald-section`\ の四角 :math:`H` は
球面上の逆格子点である。:math:`C` から :math:`H` へ向かえば散乱波の進む向きが分かる。

.. figure:: images/ewald_sphere_section.svg
   :name: fig-ewald-section
   :alt: 円の中心Cから逆格子の原点Oへ入射波の矢印、Cから円上の逆格子点Hへ散乱波の矢印が伸びる。OからHへの弦が散乱ベクトルである。
   :width: 520px
   :align: center

   散乱面で切ったEwald球。点は逆格子点、丸は原点、四角は選んだ反射を示す。
   中心からの2本の矢印は入射波と散乱波の波数ベクトルで、なす角は散乱角である。

:math:`\overrightarrow{OH}=\overrightarrow{CH}-\overrightarrow{CO}` だから、弦は
式\ :eq:`diffraction-vector`\ の散乱ベクトルである。球面上に逆格子点があると、
弾性散乱とLaue条件が同時に満たされる。結晶を回すと逆格子が :math:`O` のまわりに回り、
別の点が球面を横切る。粉末では多数の微結晶が異なる向きを取るので、同じ面間隔の反射が
入射方向のまわりに一定の :math:`2\theta` で分布する。

.. _atomic-scattering-factor:

原子散乱因子と反射強度
----------------------

非共鳴のX線では、一つの原子内に分布する電子からの散乱波も位相をもって重なる。
電子数密度 :math:`\rho_j` を原子の中心から測ると、電子1個の散乱振幅を単位とした
**原子散乱因子** はそのフーリエ変換である。

.. math::
   :label: diffraction-form-factor

   f_j(\boldsymbol q)=\int \rho_j(\boldsymbol r)e^{-i\boldsymbol q\cdot\boldsymbol r}
   \,d^3r,\qquad f_j(\boldsymbol 0)=\int\rho_j(\boldsymbol r)\,d^3r .

前方散乱では全ての電子の波が同位相で、値は電子数になる。
散乱角が大きくなるにつれて原子の異なる場所の波が打ち消し合い、通常は振幅が小さくなる。
中性子の核散乱では、電子密度の代わりに原子核の散乱長が振幅を決める。
核の散乱長は同位体に依存し、通常の熱中性子回折での角度依存性は小さい。

原子中心の位置 :math:`\boldsymbol r_j` の位相まで含めて足すと単位胞の振幅
:math:`F^-=\sum_j f_j e^{-i\boldsymbol q\cdot\boldsymbol r_j}` になる。
球対称の独立原子で異常分散を無視すると :math:`f_j` は実数で、正の位相を使う
:ref:`構造因子<scattering-structure-factor>` :math:`F_{hkl}` は反射位置で :math:`F^-` の複素共役である。
強度は振幅の絶対値の2乗に比例するので、どちらの規約でも同じ値になる。

.. math::
   :label: diffraction-intensity

   I(\boldsymbol q)\propto |L(\boldsymbol q)|^2\,|F^-(\boldsymbol q)|^2 .

同じ格子でも単位胞の中身を変えると強度が変わる。回折強度だけを測ると
構造因子の位相は直接得られない。これを位相問題と呼ぶ。

説明用の事例：SiとNaClの粉末反射
--------------------------------

Cu Kα₁線の波長を :math:`1.5405981` Å、立方慣用胞の辺をSiで :math:`5.430880` Å（SRM 640、
屈折補正なし [Hubbard1975Si]_）、NaClで :math:`5.6402` Å（26 °C [Swanson1953Salt]_）とする。
どちらもF中心で、格子が許す指数は :math:`h,k,l` が全て偶数または全て奇数のものになる。
表の位置は :math:`d=a/\sqrt{h^2+k^2+l^2}` と式\ :eq:`diffraction-bragg`\ から計算した。
最終列は一つの反射の構造因子の2乗である。粉末で観測するピークの強度には、
等価な反射の多重度、偏光、測定幾何、熱振動なども効く。表にはこれらの補正を含めていない。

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

Siの111と220の角度はNBS標準粉末表 [Morris1976Si]_ の28.443°、47.303°と表示桁で一致する。
一方、200は格子が許しても観測されない。ダイヤモンド構造では、各F格子点に
:math:`(0,0,0)` と :math:`(1/4,1/4,1/4)` の等価なSi原子が付随する。
F中心が許す指数では4格子点の波が強め合うので、慣用胞の振幅は

.. math::
   :label: diffraction-diamond

   F_{hkl}=4f_{\rm Si}\left[1+e^{2\pi i(h+k+l)/4}\right].

200では2原子の位相差が :math:`\pi` となる。これは空間群 :math:`Fd\bar3m` の
:math:`d` 映進面による\ :ref:`系統消滅<systematic-absences>`\ の例でもある。
例えば :math:`(001)` に平行な映進面の面内並進の :math:`x` 成分は :math:`1/4` で、
:math:`h00` 反射の位相を :math:`2\pi h/4` だけずらす。対称操作で結晶は重なるので、
この位相因子が1になる :math:`h=4m`\ （:math:`m` は整数）だけが残る。

NaClでは :math:`(0,0,0)` のNaと :math:`(1/2,1/2,1/2)` のClが各格子点に付随し、
位相因子が :math:`(-1)^{h+k+l}` になる。111ではNaとClの振幅が逆位相で加わる。200では同位相で加わるので、構造因子には2種の散乱因子の和が現れる。

.. math::
   :label: diffraction-salt

   F_{111}=4(f_{\rm Na}-f_{\rm Cl}),\qquad F_{200}=4(f_{\rm Na}+f_{\rm Cl}).

表は国際表の係数 [ITCFormFactors]_ を使い、:math:`s=\sin\theta/\lambda=1/(2d)` を
:math:`f(s)=\sum_{i=1}^4 a_i\exp(-b_i s^2)+c` に代入した値である。Siは中性原子、
NaとClはそれぞれ1価の陽イオンと陰イオンとして散乱因子を求めた。111では8.983と13.607、
200では8.683と12.742になり、差が現れる111の :math:`|F|^2` は200の約4.7 %になる。

.. _diffraction-interpretation-limits:

解釈と限界
----------

Bragg反射が表すのは空間と時間についての\ :ref:`平均構造<fe-local-average>`\ である。
熱振動の変位を :math:`\boldsymbol u_j` とし、平均ゼロのガウス分布に従うとする。
各原子の平均振幅にはDebye–Waller因子 :math:`\exp[-\langle(\boldsymbol q\cdot\boldsymbol u_j)^2\rangle/2]`
が掛かる。散乱角が大きい反射では同じ変位が大きな位相差を生むため、Bragg強度がより減少する。

.. _diffuse-scattering:

規則的に繰り返す平均からのずれも強度をもつ。瞬間の散乱振幅を :math:`\mathcal A` と書くと、
平均強度は次の二つの項に分かれる。

.. math::
   :label: diffraction-diffuse

   \langle|\mathcal A|^2\rangle
   =|\langle\mathcal A\rangle|^2
    +\langle|\mathcal A-\langle\mathcal A\rangle|^2\rangle .

平均の周期構造は第1項のBragg反射を生む。第2項には変位や占有の揺らぎの相関が現れ、
逆格子点の間にも広がる **散漫散乱** を生じる。熱散漫散乱まで含めてこの式で比較する場合は
散乱のエネルギー移行を積分する。先のEwald球は弾性散乱に対する作図である。

厚い完全結晶の強いX線反射や、物質との相互作用が強い電子線の回折では、多重散乱によって
運動学的な強度から大きくずれることがある。この場合の強度には、結晶中での入射波と回折波の結合を解く動力学的回折理論が必要になる（Authierの教科書）。
エネルギー移行から励起を調べる中性子非弾性散乱とRaman散乱、吸収端近傍の吸収を調べるXAFSは本稿の範囲外である。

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
