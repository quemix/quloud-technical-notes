.. _structure-factor:

構造因子と反射条件
==================

:ref:`回折<diffraction>`\ では、単位胞内の原子からの散乱波を位相込みで足す。単位胞内のどの位置に
どの原子を置くかで、同じ格子でも反射の強度が変わる。ここでは
:ref:`分率座標<coordinates>`\ と\ :ref:`逆格子<reciprocal-lattice>`\ を使って散乱波の和を表し、
:ref:`中心並進<centring-translation>`\ から
F中心・I中心の反射条件を導く。この条件は、\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で
逆格子ベクトルになる指数の条件と一致する。

**前提知識**: :ref:`分率座標<coordinates>`、:ref:`逆格子<reciprocal-lattice>`、:ref:`中心並進<centring-translation>`、
:ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`、:ref:`指数の共通因子<index-common-factor>`。

**学習目標**:

* 単位胞内の原子からの散乱波を位相込みで足し、構造因子を定義する。
* 中心並進で移り合う原子の散乱波が打ち消し合う条件から、F中心とI中心の反射条件を導く。
* 反射条件が、中心並進のある胞で逆格子ベクトルになる指数の条件と一致することを確かめる。

.. _scattering-structure-factor:

原子ごとの散乱波と構造因子
--------------------------

単位胞の格子行列を :math:`A`、その辺の双対行列を :math:`B=2\pi A^{-\mathsf T}` とする。
基本単位胞では :math:`B` の列が逆格子の基本並進ベクトルになる。
中心並進のある慣用単位胞では、列の整数結合のうち一部だけが逆格子ベクトルになる（:ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`）。

反射指数 :math:`\boldsymbol h=(h,k,l)^{\mathsf T}` は\ :ref:`共通因子で約分せず<index-common-factor>`、
散乱ベクトルを :math:`\boldsymbol g=B\boldsymbol h` とする。
分率座標 :math:`\boldsymbol s_j` にある原子 :math:`j` からの散乱波は、原点からの波に対して位相が
:math:`\boldsymbol g\cdot A\boldsymbol s_j=2\pi\boldsymbol h^{\mathsf T}\boldsymbol s_j`
だけずれる。この位相で各原子の散乱因子 :math:`f_j(\boldsymbol g)` を足すと、
単位胞の **構造因子** が得られる。

.. math::
   :label: structure-factor-sum

   F_{hkl}=\sum_j f_j(\boldsymbol g)
   \exp\!\left(2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol s_j\right)

和は選んだ単位胞内の原子について取る。単一散乱の近似では、反射の強度は
幾何学的な補正などを除いて :math:`|F_{hkl}|^2` に比例する。例えば、散乱因子が
等しい二つの原子からの波の位相が :math:`\pi` だけずれると、振幅の和はゼロになる。

:numref:`fig-structure-factor-phase-sum`\ の左右では、各原子の散乱振幅の大きさは同じである。
同位相なら和の大きさは2倍になり、逆位相なら和はゼロになる。
F中心の四つの位相因子も同じように足し合わせる（:numref:`fig-f-centering-phase-sum`）。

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

中心並進がある慣用単位胞では、各格子点に同じ単位構造がある。
原点の格子点に置いた単位構造の散乱振幅を :math:`F^{\rm motif}_{hkl}` とする。
単位構造全体を分率座標で :math:`\boldsymbol t` だけ並進すると、各原子の座標 :math:`\boldsymbol s_j` は
:math:`\boldsymbol s_j+\boldsymbol t` になる。式\ :eq:`structure-factor-sum`\ の各項に
同じ位相因子 :math:`e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol t}` が掛かるので、この因子は原子についての和の外に出せる。
ゼロを含む胞内の中心並進の集合を :math:`T` とすると、慣用単位胞の構造因子は次の積になる。

.. math::
   :label: structure-factor-centring

   F_{hkl}=S_T(hkl)F^{\rm motif}_{hkl},\qquad
   S_T(hkl)=\sum_{\boldsymbol t\in T}
   e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol t}

中心並進の因子 :math:`S_T` がゼロになる条件は、和を取る順番を変えると分かる。
一つの中心並進 :math:`\boldsymbol t_0\in T` をすべての :math:`\boldsymbol t\in T` に足し、胞内に戻すと、
元の格子点が並べ替わるだけである。胞内に戻す整数並進は位相因子を変えないので、
:math:`S_T(hkl)\,e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol t_0}=S_T(hkl)` が成り立つ。

:math:`\boldsymbol h^{\mathsf T}\boldsymbol t_0` が整数でない中心並進が一つでもあれば、左辺で :math:`S_T` に掛かる因子は1と異なる。
この等式が成り立つには :math:`S_T=0` でなければならない。逆に、すべての中心並進で整数なら、和の各項が1となり、
:math:`S_T` は :math:`T` の要素数に等しい。この整数条件は、\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で得た
条件\ :eq:`centred-reciprocal-condition`\ と一致する。

.. _systematic-absences:

整数条件を満たさない指数は逆格子ベクトルに対応しない。散乱波で見ると、中心並進で移り合う原子の波が打ち消し合い、
単位構造によらず反射が消える。これを中心並進による\ **系統消滅**\ と呼ぶ。
条件を満たす指数でも、単位構造の散乱振幅 :math:`F^{\rm motif}_{hkl}` がゼロなら反射は消える。

.. _sf-f-centering:

F中心の反射条件
----------------

F中心の慣用単位胞では、原点のほかに :math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、
:math:`(1/2,1/2,0)` の中心並進がある。式 :eq:`structure-factor-centring` に代入すると、

.. math::
   :label: structure-factor-f-factor

   S_{\rm F}=1+(-1)^{k+l}+(-1)^{h+l}+(-1)^{h+k}

となる。:math:`h,k,l` がすべて偶数かすべて奇数なら、どの2指数の和も偶数なので4項とも正で、:math:`S_{\rm F}=4`
になる。奇数と偶数が混ざると正と負が2項ずつになり、:math:`S_{\rm F}=0` になる。
例えば :math:`(100)` は消滅し、:math:`(200)` はF中心の反射条件を満たす。
これは条件 :eq:`centred-reciprocal-condition` をF中心の :math:`T` に当てはめた結果と同じである。

:numref:`fig-f-centering-phase-sum`\ では、:math:`(200)` の四つの位相因子が強め合い、
:math:`(100)` では正と負の項が打ち消し合う。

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

I中心の慣用単位胞では、原点の格子点の位相因子は1、体心 :math:`(1/2,1/2,1/2)` の格子点の
位相因子は :math:`e^{\pi i(h+k+l)}` である。この二つを足すと、

.. math::

   S_{\rm I}=1+(-1)^{h+k+l}

となる。:math:`h+k+l` が奇数なら消滅し、偶数ならI中心の反射条件を満たす。
例えば :math:`(111)` はI中心では消滅するがF中心の条件を満たし、
:math:`(110)` はI中心の条件を満たすがF中心では消滅する。
中心並進の条件を満たしても、\ :ref:`らせん・映進操作<screw-and-glide>`\ による消滅がありうる。
実際にどの反射がどの強度で現れるかは、これらの反射条件と単位構造の散乱振幅に依存する。

参考文献
--------

* IUCr, `Structure factor <https://dictionary.iucr.org/Structure_factor>`_.
* IUCr, `Reflection conditions <https://dictionary.iucr.org/Reflection_conditions>`_.
