.. _structure-factor:

構造因子と反射条件
==================

:ref:`回折<diffraction>`\ では、単位胞内の各原子からの散乱波が位相をもって足し合わされる。
そのため、同じ格子であっても、単位胞内のどの位置にどの原子を置くかによって反射の強度が変わる。
ここでは\ :ref:`分率座標<coordinates>`\ と\ :ref:`逆格子<reciprocal-lattice>`\ を用いて散乱波の和を定式化し、
\ :ref:`中心並進<centring-translation>`\ からF中心およびI中心の反射条件を導く。
さらに、この反射条件が\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で得た、
逆格子ベクトルになる指数の条件と一致することを確かめる。

**前提知識**: :ref:`分率座標<coordinates>`、:ref:`逆格子<reciprocal-lattice>`、:ref:`中心並進<centring-translation>`、
:ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`、:ref:`指数の共通因子<index-common-factor>`。

**学習目標**:

* 単位胞内の原子からの散乱波を位相込みで足し合わせ、構造因子を定義できる。
* 中心並進で移り合う原子の散乱波が打ち消し合う条件から、F中心とI中心の反射条件を導ける。
* 反射条件が、中心並進のある胞で逆格子ベクトルになる指数の条件と一致することを説明できる。

.. _scattering-structure-factor:

原子ごとの散乱波と構造因子
--------------------------

単位胞の格子行列を :math:`A`、その辺に対応する双対行列を :math:`B=2\pi A^{-\mathsf T}` とおく。
基本単位胞では :math:`B` の列がそのまま逆格子の基本並進ベクトルになるが、
中心並進をもつ慣用単位胞では、列の整数結合のうち一部だけが逆格子ベクトルになる（\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`）。

反射指数 :math:`\boldsymbol h=(h,k,l)^{\mathsf T}` は\ :ref:`共通因子で約分せず<index-common-factor>`\ にそのまま扱い、
散乱ベクトルを :math:`\boldsymbol g=B\boldsymbol h` とする。
分率座標 :math:`\boldsymbol s_j` にある原子 :math:`j` からの散乱波は、原点からの波に比べて位相が
:math:`\boldsymbol g\cdot A\boldsymbol s_j=2\pi\boldsymbol h^{\mathsf T}\boldsymbol s_j` だけずれる。
この位相因子を掛けて各原子の散乱因子 :math:`f_j(\boldsymbol g)` を足し合わせたものが、単位胞の\ **構造因子**\ である。

.. math::
   :label: structure-factor-sum

   F_{hkl}=\sum_j f_j(\boldsymbol g)
   \exp\!\left(2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol s_j\right)

和は選んだ単位胞に含まれるすべての原子についてとる。
単一散乱の近似では、幾何学的な補正などを除けば、反射強度は :math:`|F_{hkl}|^2` に比例する。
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
単位構造全体を分率座標で :math:`\boldsymbol t` だけ並進すると、各原子の座標 :math:`\boldsymbol s_j` は
:math:`\boldsymbol s_j+\boldsymbol t` に移る。
このとき、式\ :eq:`structure-factor-sum`\ の各項には共通の位相因子 :math:`e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol t}` が掛かるため、
この因子を原子についての和の外にくくり出せる。
ゼロ（原点）を含む胞内の中心並進の集合を :math:`T` とすれば、慣用単位胞の構造因子は次の積の形に分離できる。

.. math::
   :label: structure-factor-centring

   F_{hkl}=S_T(hkl)F^{\rm motif}_{hkl},\qquad
   S_T(hkl)=\sum_{\boldsymbol t\in T}
   e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol t}

ここで、中心並進の因子 :math:`S_T(hkl)` がゼロになる条件は、和をとる順番の並べ替えから簡単に導ける。
任意の中心並進 :math:`\boldsymbol t_0\in T` を一つ選び、すべての :math:`\boldsymbol t\in T` に足したうえで単位胞内に戻すと、
胞内の格子点が並べ替わるだけで集合 :math:`T` 自体は変わらない。
また、胞内に戻すための整数並進は位相因子を変えないため、和の前後を比べて
:math:`S_T(hkl)\,e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol t_0}=S_T(hkl)` が成り立つ。

もし :math:`\boldsymbol h^{\mathsf T}\boldsymbol t_0` が整数にならない中心並進が一つでもあれば、
左辺で :math:`S_T` に掛かる位相因子は1と異なるため、この等式が成り立つには :math:`S_T=0` でなければならない。
逆に、すべての中心並進について :math:`\boldsymbol h^{\mathsf T}\boldsymbol t_0` が整数であれば、和の各項はすべて1となり、
:math:`S_T` は :math:`T` の要素数（慣用単位胞内の格子点数）に等しくなる。
この整数条件は、\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で導いた条件\ :eq:`centred-reciprocal-condition`\ と完全に一致する。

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

なお、中心並進の条件を満たす反射であっても、\ :ref:`らせん・映進操作<screw-and-glide>`\ によってさらに消滅する場合がある。
実際にどの反射がどの程度の強度で観測されるかは、これらの反射条件と単位構造の散乱振幅 :math:`F^{\rm motif}_{hkl}` の双方によって決まる。

参考文献
--------

* IUCr, `Structure factor <https://dictionary.iucr.org/Structure_factor>`_.
* IUCr, `Reflection conditions <https://dictionary.iucr.org/Reflection_conditions>`_.
