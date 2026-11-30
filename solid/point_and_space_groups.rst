.. _point-and-space-groups:

点群と空間群
============

結晶の原子配置を保つ\ :ref:`対称操作<crystal-symmetry-operations>`\ の全体が空間群であり、
各操作の線形部分を集めたものが点群である。同じ\ :ref:`ブラベー格子型<bravais-lattice-types>`\ でも、
格子点に置く原子の配置が異なれば、結晶の対称性は異なりうる。

**前提知識**: :ref:`結晶の対称操作<crystal-symmetry-operations>`、:ref:`ブラベー格子型<bravais-lattice-types>`、
:ref:`分率座標<coordinates>`、:ref:`方向指数とMiller指数<crystal-directions-planes>`、:ref:`構造因子<scattering-structure-factor>`。

**学習目標**:

* 空間群・並進部分群・点群の関係を説明し、らせん操作と映進操作が点群に何を残すかを示す。
* らせん操作と映進操作が特定の反射を消す条件を、構造因子の位相から導く。
* 点群の操作から、等価な方向と面の族を求める。
* 非対称単位の原子と対称操作から、単位胞内の原子座標を展開する。
* 反転対称性が自発分極を禁じる理由を説明し、対称性が分極を許すことと、実際に分極が生じることを区別する。

.. _crystal-space-group:

空間群と並進部分群
------------------

ある結晶の原子配置を保つ操作をすべて集めたものが **空間群** :math:`\mathcal G` である。
このうち線形部分が :math:`I` の操作、つまり結晶を保つ純粋な並進の集まりを並進部分群
:math:`\mathcal T` と呼ぶ。対応する並進ベクトルの集合が、その結晶の格子である。
例えばF中心の慣用単位胞を用いる場合は、胞の辺を整数倍した並進に加え、
:ref:`中心並進<centring-translation>`\ も :math:`\mathcal T` に含まれる。
三次元の結晶の空間群は、230種類の\ :ref:`空間群型<space-group-type-number>`\ に分類される。

.. _screw-and-glide:

空間群の操作には、回転に軸方向の並進が伴うらせん操作や、鏡映に面に沿った並進が
伴う映進操作もある。例えば :math:`z` 軸方向の格子周期を :math:`c` とすると、
:math:`2_1` らせん操作は、この軸のまわりの180度回転と軸方向への :math:`c/2` の並進を組み合わせた操作である。
2回施すと回転は一周し、:math:`c` の純粋な並進が残る。
原子の座標を展開したり回折の反射条件を調べたりするときは、この並進部分も必要になる。

.. _screw-glide-absences:

らせん・映進による系統消滅
--------------------------

らせん操作や映進操作の並進部分は、特定の反射を原子の配置によらず消すことがある。
分率座標での操作を :math:`\boldsymbol s\mapsto W\boldsymbol s+\boldsymbol w`\ （式\ :eq:`crystal-symmetry-fractional`）とすると、
操作は結晶を自分自身に重ねるので、各原子 :math:`j` を移した先 :math:`W\boldsymbol s_j+\boldsymbol w` には、整数の並進を除いて同じ元素の原子がある。
\ :ref:`構造因子<scattering-structure-factor>`\ の和\ :eq:`structure-factor-sum`\ は原子の並べ替えでは変わらず、整数の並進は位相を変えないので、

.. math::
   :label: screw-glide-phase

   F_{\boldsymbol h}=\sum_j f_j\,e^{2\pi i\,\boldsymbol h^{\mathsf T}(W\boldsymbol s_j+\boldsymbol w)}
   =e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol w}\,F_{W^{\mathsf T}\boldsymbol h}

が成り立つ。:math:`W=A^{-1}QA` より、指数 :math:`W^{\mathsf T}\boldsymbol h` の散乱ベクトルは :math:`B=2\pi A^{-\mathsf T}` を使って :math:`BW^{\mathsf T}\boldsymbol h=Q^{\mathsf T}B\boldsymbol h` となり、直交行列 :math:`Q^{\mathsf T}` は長さを保つ。
したがって指数 :math:`\boldsymbol h` と :math:`W^{\mathsf T}\boldsymbol h` の散乱ベクトルは同じ長さをもち、球対称な原子の散乱因子 :math:`f_j` は両者で等しい。

:math:`W^{\mathsf T}\boldsymbol h=\boldsymbol h` となる反射では、式\ :eq:`screw-glide-phase`\ は :math:`F_{\boldsymbol h}(1-e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol w})=0` となる。
したがって、:math:`\boldsymbol h^{\mathsf T}\boldsymbol w` が整数でなければ :math:`F_{\boldsymbol h}=0` で、反射は消える。
:math:`W^{\mathsf T}\boldsymbol h=\boldsymbol h` を満たすのは、らせん軸に沿った列の反射（:math:`z` 軸のらせん軸なら :math:`00l`）や、映進面に平行な面内の反射（:math:`z` に垂直な映進面なら :math:`hk0`）である。
例えば :math:`z` 軸の :math:`2_1` らせん操作では :math:`\boldsymbol w=(0,0,1/2)` なので、:math:`00l` は :math:`l` が奇数のとき消える。
らせん軸や映進面が原点を通らないときは、その上の点を :math:`\boldsymbol c` として並進部分が :math:`\boldsymbol w=\boldsymbol w_0+(I-W)\boldsymbol c` になる（:math:`\boldsymbol w_0` は原点を通る場合の並進部分）。しかし :math:`W^{\mathsf T}\boldsymbol h=\boldsymbol h` の反射では :math:`\boldsymbol h^{\mathsf T}(I-W)\boldsymbol c=\bigl((I-W^{\mathsf T})\boldsymbol h\bigr)^{\mathsf T}\boldsymbol c=0` なので、消滅条件は軸や面の位置によらない。
:math:`W=I` とした場合が\ :ref:`中心並進による系統消滅<systematic-absences>`\ であり、ここでの条件はそれを線形部分のある操作へ広げたものである。

\ :ref:`構造因子と回折強度の事例<sf-silicon-salt-example>`\ で消えたSiの200反射は、\ :ref:`空間群<hermann-mauguin-symbols>` :math:`Fd\bar3m` の :math:`d` 映進面による系統消滅の例である。
:math:`(001)` に平行な映進面の面内並進の :math:`x` 成分は :math:`1/4` である。:math:`h00` 反射はこの面に平行な :math:`hk0` に含まれるので、映進の並進部分は :math:`h00` 反射の位相を :math:`2\pi h/4` だけずらす。
この位相因子が1になる :math:`h=4m`\ （:math:`m` は整数）の反射だけが残るので、F中心が許す200は消え、400は残る。

.. _crystal-point-group:

点群と空間群の関係
------------------

空間群の各操作 :math:`\{Q\mid\boldsymbol t\}` から並進部分を除いて線形部分 :math:`Q` を取り出すと、
**点群** :math:`\mathcal P` が得られる。同じ :math:`Q` をもつ空間群の操作を
:math:`g_1`、:math:`g_2` とすると、合成 :math:`g_1g_2^{-1}` の線形部分は
:math:`QQ^{-1}=I` となる（式\ :eq:`crystal-symmetry-composition`）。この合成も結晶を保つため、並進部分群 :math:`\mathcal T` に属する。
つまり、同じ線形部分をもつ空間群の操作どうしは格子並進の違いしかない。この格子並進の違いを同一視してひとまとめにすると、
点群の一つの操作に対応する。この関係を剰余群の表記で :math:`\mathcal G/\mathcal T\simeq\mathcal P` と書く。
三次元の結晶学的な点群は32種類である。

先の :math:`2_1` らせん操作の例では、点群に残るのは180度回転である。同じ点群の
操作でも、空間群では純粋な回転として現れる場合と、らせん操作として現れる場合がある。
:ref:`対称操作による波数の変換<kpoint-symmetry-mapping>`\ には線形部分だけを使うが、
:ref:`構造因子<scattering-structure-factor>`\ には並進部分も位相 :math:`e^{2\pi i\,\boldsymbol h^{\mathsf T}\boldsymbol w}` として入る（式\ :eq:`screw-glide-phase`）。

.. |equivalent-direction-families| replace:: 等価な方向と面の族

.. _equivalent-directions:

|equivalent-direction-families|
-------------------------------

:ref:`方向指数<crystal-direction-index>` :math:`[uvw]` は1本の方向、\ :ref:`Miller指数<lattice-planes-miller>` :math:`(hkl)` は1組の平行な格子面を指す。
結晶の対称操作で移り合う方向をまとめたものが方向の族であり、面についても同様に族を作る
（:numref:`lt-index-brackets`。International Tables for Crystallography, Vol. A (2006), `§1.1.4 <https://it.iucr.org/Ab/ch1o1v0001/sec1o1o4.pdf>`__）。
同じ族の二つの方向に沿って見ると、原子の並びは対称性で対応する。外場や磁気秩序を含め、測定時の結晶の状態も
この対称操作を保つなら、対応する方向に沿って測る物性は等しい。

.. list-table:: 方向と面の指数の括弧
   :name: lt-index-brackets
   :header-rows: 1
   :widths: 18 82

   * - 表記
     - 指すもの
   * - :math:`[uvw]`
     - 1本の方向。格子ベクトル :math:`A\boldsymbol u` の向き
   * - :math:`\langle uvw\rangle`
     - :math:`[uvw]` と対称操作で移り合う方向の集まり
   * - :math:`(hkl)`
     - 1組の平行な格子面。法線は逆格子ベクトル :math:`B\boldsymbol h`
   * - :math:`\{hkl\}`
     - :math:`(hkl)` と対称操作で移り合う面の集まり

どの方向や面が等価かは、結晶の点群で決まる。並進で2点を同じだけ動かしても、その間の方向は変わらない。
面を平行移動しても法線の向きは変わらない。したがって、指数の変換には操作の線形部分 :math:`Q` だけを使う。

方向指数を並べた列ベクトルを :math:`\boldsymbol u=(u,v,w)^{\mathsf T}` とし、:math:`Q` を格子基底で表す行列を
:math:`W=A^{-1}QA` とする（式\ :eq:`crystal-symmetry-fractional`）。方向ベクトル :math:`A\boldsymbol u` を変換すると
:math:`QA\boldsymbol u=A(W\boldsymbol u)` となるので、新しい方向指数は :math:`W\boldsymbol u` である。

面指数 :math:`\boldsymbol h=(h,k,l)^{\mathsf T}` は、格子面の法線を逆格子基底 :math:`B=2\pi A^{-\mathsf T}` で表した係数である。
:math:`Q` は直交行列（:math:`Q=Q^{-\mathsf T}`）であり :math:`Q=AWA^{-1}` なので、:math:`Q=A^{-\mathsf T}W^{-\mathsf T}A^{\mathsf T}` と書ける。
したがって法線は :math:`QB\boldsymbol h=2\pi A^{-\mathsf T}W^{-\mathsf T}\boldsymbol h=B(W^{-\mathsf T}\boldsymbol h)` に移り、
新しい面指数は :math:`W^{-\mathsf T}\boldsymbol h` となる。

点群 :math:`\mathcal P` の各操作を格子基底で表した行列の集合を
:math:`\mathcal W` と書くと、方向の族と面の族は次のように表せる。

.. math::
   :label: equivalent-direction-family

   \langle uvw\rangle=\{\,W\boldsymbol u\mid W\in\mathcal W\,\},\qquad
   \{hkl\}=\{\,W^{-\mathsf T}\boldsymbol h\mid W\in\mathcal W\,\}.

並進が作用しないので、らせん軸や映進面は、対応する回転や鏡映と同じ族を作る。

族に含まれる方向の数は、点群にどの操作があるかによって変わる。

* 立方晶の\ :ref:`点群記号<hermann-mauguin-symbols>` :math:`m\bar3m`\ （48個の操作）は、立方慣用単位胞の基底で、成分の並べ替えと符号の反転をすべて含む。
  例えば :math:`z` 軸まわりの90度回転は :math:`[100]` を :math:`[010]` へ移す。
  :math:`\langle100\rangle` は :math:`\pm[100]`、:math:`\pm[010]`、:math:`\pm[001]` の6方向、
  :math:`\langle110\rangle` は12方向、:math:`\langle111\rangle` は8方向である。
* 正方晶の :math:`4/mmm`\ （16個の操作）には、:math:`c` 軸を :math:`a` 軸へ移す操作がない。
  :math:`\langle100\rangle` は :math:`\pm[100]` と :math:`\pm[010]` の4方向であり、:math:`\pm[001]` は別の族 :math:`\langle001\rangle` に属する。
* 極性の点群 :math:`4mm`\ （8個の操作）には、:math:`c` 軸を反転する操作もない。
  :math:`[001]` と :math:`[00\bar1]` は別の族に属する。

一般に、:math:`[uvw]` と :math:`[\bar u\bar v\bar w]` が同じ族に入るのは、
反転のように :math:`\boldsymbol u` を :math:`-\boldsymbol u` へ移す操作が点群にあるときに限る（:ref:`反転対称性と自発分極<inversion-and-polarization>`）。

方向の族と面の族に同じ指数が並ぶかどうかは、基底にもよる。立方慣用単位胞の直交基底では
:math:`W` は直交行列で :math:`W^{-\mathsf T}=W` なので、:math:`\langle uvw\rangle` と :math:`\{uvw\}` に同じ指数が並ぶ。

一方、六方晶の基底（:math:`\gamma=120^\circ`）は直交基底ではないため :math:`W^{-\mathsf T}\neq W` となり、
:math:`c` 軸まわりの60度回転は :math:`\boldsymbol a_1` を :math:`\boldsymbol a_1+\boldsymbol a_2` へ移す。
このように斜交した基底では、族の要素はもとの指数の並べ替えと符号の反転だけでは求まらない。
実際、点群 :math:`6/mmm` の :math:`\langle100\rangle` は :math:`\pm[100]`、:math:`\pm[010]`、:math:`\pm[110]` の6方向であるのに対し、
:math:`\{100\}` は :math:`\pm(100)`、:math:`\pm(010)`、:math:`\pm(1\bar10)` の6組となり、三つ目の指数の組が異なる。

.. _asymmetric-unit-and-cif:

非対称単位と原子座標の展開
--------------------------

非対称単位は、空間群の操作で空間全体に展開できる領域である。
:ref:`CIF<lt-cif>` に対称操作と代表原子の\ :ref:`分率座標<coordinates>`\ がある場合、式
:eq:`crystal-symmetry-fractional` を使って単位胞内の等価な原子を求められる。
単位胞の外に出た座標は、各成分が :math:`[0,1)` に入るよう整数を足し引きして戻す。

:numref:`fig-asymmetric-unit-inversion`\ に具体例を示す。代表原子 :math:`(1/4,1/4,0)` に原点での反転
:math:`(x,y,z)\mapsto(-x,-y,-z)` を施すと、単位胞の外の :math:`(-1/4,-1/4,0)` に移る。
ここに格子並進 :math:`(1,1,0)` を加えて単位胞内に戻すと、:math:`(3/4,3/4,0)` を得る。
格子並進は結晶全体の配置を保つので、胞内に戻した点も代表原子と対称性で等価である。
一方、反転中心 :math:`(0,0,0)` にある原子に反転を施すと元と同じ位置に戻るため、重複して数えず1個として扱う。

.. figure:: images/asymmetric_unit_inversion.svg
   :name: fig-asymmetric-unit-inversion
   :alt: 分率座標で(1/4,1/4)の原子を反転し、胞外の(-1/4,-1/4)から(1,1)だけ並進して胞内の(3/4,3/4)を得る。
   :width: 88%
   :align: center

   :math:`z=0` の断面。白抜きの丸がCIFにあると仮定した代表原子、×が反転直後の位置、
   塗りつぶした丸が単位胞内に折り戻した等価な原子である。ひし形は反転中心の原点を示す。

.. _inversion-and-polarization:

反転対称性と自発分極
--------------------

ブラベー格子型は格子点の並びを分類し、空間群はそこに置いた原子配置の対称性を表す。
例えば\ :ref:`チタン酸バリウムの立方晶相<batio3-crystal-phases>`\ では、反転操作で原子配置が保たれる。

一方、分極 :math:`\boldsymbol P` は極性ベクトルなので、反転で符号が変わって :math:`-\boldsymbol P` になる。
反転対称な構造では反転の前後で結晶が一致するため、:math:`\boldsymbol P` と :math:`-\boldsymbol P` が同じ構造の分極を表さなければならない。
周期結晶の分極は\ :ref:`分極の量子<fo-polarization-quantum>`\ の整数倍だけ不定なので、この条件は分極の量子を法として
:math:`\boldsymbol P\equiv-\boldsymbol P` となり、分極の各成分は0か分極の量子の半分に制限される。
どちらの場合も、反転対称な構造は\ :ref:`自発分極をもたない<polarization-inversion>`。\ :ref:`自発分極<spontaneous-polarization>`\ は、
反転対称な参照構造からの分極の変化として測られる量だからである。

チタン酸バリウムの正方晶相では反転対称性が失われ、長軸方向の分極が許される。
実際に分極が生じるか、その大きさがいくらかは、原子変位と電子状態で決まる。

.. _psg-references:

参考文献
--------

* IUCr, `Space group <https://dictionary.iucr.org/Space_group>`_.
* IUCr, `Point group <https://dictionary.iucr.org/Point_group>`_.
* IUCr, `The structure of space groups <https://it.iucr.org/Ac/ch1o3v0001/sec1o3o3/>`_.
* IUCr, `Asymmetric unit <https://dictionary.iucr.org/Asymmetric_unit>`_.

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
