.. _structure-factor:

構造因子と回折強度
==================

:secref:`回折とBragg条件<diffraction>`\ では、反射が現れうる方向が格子の周期性だけで決まることを見た。
各反射の強さは、単位胞内の各原子からの散乱波が位相をもって足し合わされた結果で決まる。
そのため、同じ格子でも、単位胞内のどの位置にどの原子を置くかによって反射の強度が変わる。
ここでは、原子散乱因子と\ :ref:`分率座標<coordinates>`\ を用いて散乱波の和を定式化し、
\ :ref:`中心並進<centring-translation>`\ からF中心およびI中心の反射条件を導く。
続いて、SiとNaClの粉末反射で、反射の消滅と強度の差を原子配置から説明する。
最後に、熱振動や平均構造からのずれが強度に与える影響を述べる。

**前提知識**: :ref:`回折とBragg条件<diffraction>`、:ref:`分率座標<coordinates>`、
:ref:`原子の密度の重ね合わせ<periodic-atomic-sum>`、:ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`、
:ref:`指数の共通因子<index-common-factor>`。

**学習目標**:

* 原子散乱因子を原子内の電子密度から定義し、単位胞内の原子からの散乱波を位相込みで足し合わせて構造因子を定義できる。
* 中心並進で移り合う原子の散乱波が打ち消し合う条件から、F中心とI中心の反射条件を導き、逆格子ベクトルになる指数の条件と一致することを説明できる。
* SiとNaClの反射を例に、反射の消滅と強度の違いを原子配置から説明できる。

.. _atomic-scattering-factor:

原子散乱因子
------------

非共鳴のX線回折では、一つの原子内に広がって分布する電子からの散乱波も、互いに位相をもって重なり合う。
原子の中心から測った電子数密度を :math:`\rho_j(\boldsymbol r)` とすると、電子1個の散乱振幅を単位とした\ **原子散乱因子**\ は、\ :ref:`原子の密度の重ね合わせ<periodic-atomic-sum>`\ の :math:`f_j` と同じく、そのフーリエ変換で与えられる。

.. math::
   :label: diffraction-form-factor

   f_j(\boldsymbol q)=\int \rho_j(\boldsymbol r)e^{-i\boldsymbol q\cdot\boldsymbol r}
   \,d^3r,\qquad f_j(\boldsymbol 0)=\int\rho_j(\boldsymbol r)\,d^3r .

前方散乱（:math:`\boldsymbol q=\boldsymbol 0`）では原子内のすべての電子からの波が同位相で足し合わされるため、原子散乱因子はその原子の電子数に等しい。
散乱角が大きくなるにつれ、原子内の異なる位置からの波が打ち消し合うため、通常は :math:`|\boldsymbol q|` の増加とともに振幅が減る。
なお、中性子の核散乱では電子密度の代わりに原子核の散乱長が振幅を決める。核の散乱長は同位体に依存し、通常の熱中性子回折では角度依存性が小さい。

.. _scattering-structure-factor:

原子ごとの散乱波と構造因子
--------------------------

単位胞の格子行列を :math:`A`、その辺に対応する双対行列を :math:`B=2\pi A^{-\mathsf T}` とおく。
基本単位胞では :math:`B` の列がそのまま逆格子の基本並進ベクトルになるが、
中心並進をもつ慣用単位胞では、列の整数結合のうち一部だけが逆格子ベクトルになる（\ :secref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`）。

反射指数 :math:`\boldsymbol h=(h,k,l)^{\mathsf T}` は\ :ref:`共通因子で約分せず<index-common-factor>`\ にそのまま扱い、
散乱ベクトル :math:`\boldsymbol q` を :math:`\boldsymbol G=B\boldsymbol h` にとる。
分率座標 :math:`\boldsymbol s_j` にある原子 :math:`j` からの散乱波は、原点からの波に比べて位相が
:math:`\boldsymbol G\cdot A\boldsymbol s_j=2\pi\boldsymbol h^{\mathsf T}\boldsymbol s_j` だけずれる。
この位相因子を掛けて各原子の散乱因子 :math:`f_j(\boldsymbol G)` を足し合わせたものが、単位胞の\ **構造因子**\ である。

.. math::
   :label: structure-factor-sum

   F_{hkl}=\sum_j f_j(\boldsymbol G)
   \exp\!\left(2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol s_j\right)

和は選んだ単位胞内のすべての原子についてとる。

\ :ref:`回折とBragg条件<laue-condition>`\ の単位構造の因子は、原子の位置 :math:`\boldsymbol r_j=A\boldsymbol s_j` を使って
:math:`F^-=\sum_j f_j e^{-i\boldsymbol q\cdot\boldsymbol r_j}` と書ける。
球対称の独立原子を仮定し異常分散を無視すれば :math:`f_j` は実数であり、正の位相規約を用いる構造因子 :math:`F_{hkl}` は、反射位置 :math:`\boldsymbol q=\boldsymbol G` において :math:`F^-` の複素共役に等しい。
観測される回折強度は振幅の絶対値の2乗に比例する（式\ :eq:`diffraction-intensity`）ため、どちらの位相規約をとっても強度は同じ値になる。
したがって単一散乱の近似では、幾何学的補正などを除けば、反射強度は :math:`|F_{hkl}|^2` に比例する。
ただし、回折強度（振幅の2乗）だけを測っても構造因子の位相情報は直接得られない。この制約を\ **位相問題**\ と呼ぶ。

:math:`F^-` は、\ :secref:`原子の密度の重ね合わせ<periodic-atomic-sum>`\ で求めた電子密度のフーリエ係数と :math:`F^-(\boldsymbol G)=V\rho_{\boldsymbol G}` の関係にある（:math:`V` は単位胞の体積）。
X線の反射は、結晶の電子密度のフーリエ成分を一つずつ取り出して観測していることになる。

例えば、散乱因子が等しい二つの原子からの波の位相が :math:`\pi` だけずれると、振幅の和はちょうどゼロになる。
この位相の足し合わせを模式的に示したのが\ :numref:`fig-structure-factor-phase-sum`\ である。
左右いずれでも各原子の散乱振幅の大きさは等しいが、同位相で足すと和の大きさは2倍になり、逆位相で足すとゼロに戻る。
後述するF中心の四つの位相因子も、これと同じようにベクトル和として足し合わせられる（\ :numref:`fig-f-centering-phase-sum`）。

.. figure:: images/structure_factor_phase_sum.svg
   :name: fig-structure-factor-phase-sum
   :alt: 同じ振幅の矢印を同じ向きに足すと2f、逆向きに足すと始点に戻ってゼロになる。
   :width: 100%
   :align: center

   二つの矢印は散乱振幅の大きさと位相を表し、見分けやすいよう縦にずらしている。
   黒丸は和の終点を示す。右では位相差が :math:`\pi` なので、二つ目の矢印が左を向く。

.. _sf-centring-extinction:

中心並進による打ち消し
----------------------

中心並進がある慣用単位胞では、胞内の各格子点に同じ単位構造が繰り返し配置されている。
原点の格子点に置かれた単位構造の散乱振幅を :math:`F^{\rm motif}_{hkl}` とおく。
単位構造全体を分率座標で :math:`\boldsymbol\tau` だけ並進すると、各原子の座標 :math:`\boldsymbol s_j` は
:math:`\boldsymbol s_j+\boldsymbol\tau` に移る。
このとき、式\ :eq:`structure-factor-sum`\ の各項には共通の位相因子 :math:`e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol\tau}` が掛かるため、
この因子を原子についての和の外にくくり出せる。
原点（零ベクトル）と胞内の中心並進からなる\ :ref:`集合<centring-translation>` :math:`T`\ （式\ :eq:`centred-lattice`）について和をとれば、慣用単位胞の構造因子は次の積の形に分離できる。

.. math::
   :label: structure-factor-centring

   F_{hkl}=S_T(hkl)F^{\rm motif}_{hkl},\qquad
   S_T(hkl)=\sum_{\boldsymbol\tau\in T}
   e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol\tau}

ここで、中心並進の因子 :math:`S_T(hkl)` がゼロになる条件は、和をとる順番の並べ替えから簡単に導ける。
任意の中心並進 :math:`\boldsymbol\tau_0\in T` を一つ選び、すべての :math:`\boldsymbol\tau\in T` に足したうえで単位胞内に戻すと、
胞内の格子点が並べ替わるだけで集合 :math:`T` 自体は変わらない。
また、胞内に戻すための整数並進は位相因子を変えないため、和の前後を比べて
:math:`S_T(hkl)\,e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol\tau_0}=S_T(hkl)` が成り立つ。

もし :math:`\boldsymbol h^{\mathsf T}\boldsymbol\tau_0` が整数にならない中心並進が1つでもあれば、
左辺で :math:`S_T` に掛かる位相因子は1と異なるため、この等式が成り立つには :math:`S_T=0` でなければならない。
逆に、すべての中心並進について :math:`\boldsymbol h^{\mathsf T}\boldsymbol\tau_0` が整数であれば、和の各項はすべて1となり、
:math:`S_T` は :math:`T` の要素数（慣用単位胞内の格子点数）に等しくなる。
この整数条件は、\ :secref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で導いた条件\ :eq:`centred-reciprocal-condition`\ と完全に一致する。

.. _systematic-absences:

すなわち、整数条件を満たさない指数は逆格子ベクトルに対応しない。
散乱波の観点から見れば、中心並進で移り合う原子からの波が互いに打ち消し合い、単位構造の中身によらず反射が消えることになる。
このような消滅を中心並進による\ **系統消滅**\ と呼ぶ。
なお、中心並進の条件を満たす指数であっても、単位構造の散乱振幅 :math:`F^{\rm motif}_{hkl}` 自体がゼロであれば反射は消える。

.. _sf-f-centering:

F中心の反射条件
----------------

F中心の慣用単位胞には、原点のほかに :math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、:math:`(1/2,1/2,0)` の3つの中心並進がある。
これらを式\ :eq:`structure-factor-centring`\ に代入すると、中心並進の因子は

.. math::
   :label: structure-factor-f-factor

   S_{\rm F}=1+(-1)^{k+l}+(-1)^{h+l}+(-1)^{h+k}

となる。:math:`h,k,l` がすべて偶数、またはすべて奇数であれば、どの2指数の和も偶数になるため4項すべてが正となり、:math:`S_{\rm F}=4` になる。
一方、奇数と偶数が混在すると正と負が2項ずつ現れて打ち消し合い、:math:`S_{\rm F}=0` となる。
例えば :math:`(100)` は消滅し、:math:`(200)` はF中心の反射条件を満たす。
これは、条件\ :eq:`centred-reciprocal-condition`\ をF中心の :math:`T` に当てはめた結果と一致する。

:numref:`fig-f-centering-phase-sum`\ にその様子を示す。:math:`(200)` では四つの位相因子が同じ向きに足されて強め合うのに対し、
:math:`(100)` では正と負の項が2本ずつ打ち消し合ってゼロに戻る。

.. figure:: images/f_centering_phase_sum.svg
   :name: fig-f-centering-phase-sum
   :alt: 上の(200)では右向きの四本の矢印を足して4になる。下の(100)では右向き二本と左向き二本を足し、0に戻る。
   :width: 90%
   :align: center

   矢印は式 :eq:`structure-factor-f-factor` の4項を上から順に表す。右向きが
   :math:`+1`、左向きが :math:`-1` で、点線で上下を結んで前の矢印の終点から足している。
   黒丸は和 :math:`S_{\rm F}` の値を示す。

I中心の反射条件
----------------

I中心の慣用単位胞では、原点の格子点の位相因子は1、体心 :math:`(1/2,1/2,1/2)` の格子点の位相因子は
:math:`e^{\pi i(h+k+l)}` である。この二つを足し合わせると、

.. math::

   S_{\rm I}=1+(-1)^{h+k+l}

が得られる。したがって、:math:`h+k+l` が奇数なら消滅し、偶数ならI中心の反射条件を満たす。
例えば、:math:`(111)` はI中心では消滅するがF中心の条件を満たし、逆に :math:`(110)` はI中心の条件を満たすがF中心では消滅する。

なお、中心並進の条件を満たす反射であっても、結晶の対称性によってさらに消滅する場合がある。その条件は後の章の\ :secref:`らせん・映進による系統消滅<screw-glide-absences>`\ で導く。
実際にどの反射がどれくらいの強度で観測されるかは、これらの反射条件と単位構造の散乱振幅 :math:`F^{\rm motif}_{hkl}` の両方で決まる。

.. _sf-silicon-salt-example:

説明用の事例：SiとNaClの反射強度
--------------------------------

\ :secref:`回折とBragg条件の事例<diffraction-lattice-example>`\ では、Cu Kα₁線でのSiとNaClの111・200・220の反射角を、格子定数と指数だけから求めた。
どちらもF中心の格子をもつので、これらの指数はすべて中心並進の条件を満たし、:math:`S_{\rm F}=4` である。
各反射の強さの違いは、F格子点1つあたりの単位構造の因子 :math:`F^{\rm motif}_{hkl}` で決まる。
下の表の最終列は一つの反射に対する構造因子の2乗である。
なお、実際の粉末回折で観測されるピーク強度には、等価な反射の多重度、偏光因子、測定幾何、熱振動などの影響も加わるが、表にはこれらの補正を含めていない。

.. list-table:: 立方慣用胞あたりの構造因子とその2乗（電子数を単位にした振幅の2乗）
   :name: tbl-sf-silicon-salt
   :header-rows: 1

   * - 結晶
     - :math:`hkl`
     - :math:`F_{hkl}`
     - :math:`|F_{hkl}|^2`
   * - Si
     - 111
     - :math:`4f_{\rm Si}(1-i)`
     - 3552.2
   * - Si
     - 200
     - 0
     - 0（消滅）
   * - Si
     - 220
     - :math:`8f_{\rm Si}`
     - 4864.1
   * - NaCl
     - 111
     - :math:`4(f_{\rm Na}-f_{\rm Cl})`
     - 342.0
   * - NaCl
     - 200
     - :math:`4(f_{\rm Na}+f_{\rm Cl})`
     - 7344.3
   * - NaCl
     - 220
     - :math:`4(f_{\rm Na}+f_{\rm Cl})`
     - 5301.0

**Siの反射と200の消滅**:
200はF中心の格子で許される指数であるにもかかわらず、ピークは観測されない。
ダイヤモンド構造では、各F格子点に :math:`(0,0,0)` と :math:`(1/4,1/4,1/4)` の位置を占める等価な2個のSi原子が付随する。
F中心が許す指数では4つの格子点からの波が強め合うため、慣用胞の構造因子は

.. math::
   :label: diffraction-diamond

   F_{hkl}=4f_{\rm Si}\left[1+e^{2\pi i(h+k+l)/4}\right].

となる。200では :math:`h+k+l=2` となり、2つの原子からの波の位相差が :math:`\pi` となって完全に打ち消し合う。
111では位相因子が :math:`e^{3\pi i/2}=-i`、220では :math:`e^{2\pi i}=1` なので、表の :math:`F_{hkl}` の列の式になる。
この消滅は、結晶の対称性から見ると、空間群 :math:`Fd\bar3m` の :math:`d` 映進面による系統消滅にあたる（\ :secref:`らせん・映進による系統消滅<screw-glide-absences>`）。

**NaClの反射と強度の差**:
NaClでは、各格子点に :math:`(0,0,0)` のNaと、\ :ref:`慣用単位胞の4つのClの位置<crystal-structure-coordinates>`\ のうち :math:`(1/2,1/2,1/2)` のClが付随し、両者の位相因子は :math:`(-1)^{h+k+l}` になる。
そのため、111ではNaとClの散乱振幅が逆位相で引き算されるのに対し、200と220では同位相で足し算される。

.. math::
   :label: diffraction-salt

   F_{111}=4(f_{\rm Na}-f_{\rm Cl}),\qquad F_{200}=4(f_{\rm Na}+f_{\rm Cl}).

表の値は国際表の係数 [ITCFormFactors]_ を用い、:math:`s=\sin\theta/\lambda=1/(2d)` を
:math:`f(s)=\sum_{i=1}^4 a_i\exp(-b_i s^2)+c` に代入して計算した。
Siは中性原子、NaとClはそれぞれ1価の陽イオンと陰イオンとして散乱因子を求めている。
NaとClの散乱因子は111で8.983と13.607、200で8.683と12.742となり、差が現れる111の :math:`|F|^2` は200の約4.7 %にとどまる。

.. _sf-interpretation-limits:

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
散乱のエネルギー移行を積分して扱う（\ :ref:`Ewald球<ewald-sphere>`\ は弾性散乱に対する作図である）。

多重散乱が強い場合に運動学的近似の強度から外れることは、\ :secref:`回折とBragg条件の解釈と限界<diffraction-interpretation-limits>`\ で述べた。

.. _sf-related:

関連資料
--------

* :ref:`回折とBragg条件<diffraction>`
* :ref:`周期関数とフーリエ級数<periodic>`
* :ref:`らせん・映進による系統消滅<screw-glide-absences>`

.. _sf-references:

参考文献
--------

* IUCr, `Structure factor <https://dictionary.iucr.org/Structure_factor>`_.
* IUCr, `Reflection conditions <https://dictionary.iucr.org/Reflection_conditions>`_ および `Zonal reflection conditions <https://dictionary.iucr.org/Zonal_reflection_conditions>`_.

.. [ITCFormFactors] A. J. C. Wilson (ed.), *International Tables for Crystallography, Vol. C* (1992),
   Table 6.1.1.4. `IUCrによる係数の定義 <https://dictionary.iucr.org/Cromer%E2%80%93Mann_coefficients>`_.

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
