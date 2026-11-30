.. _periodic_boundary:

超胞とバンドの折り返し
======================

同じ結晶であっても、単位胞をいくつかまとめた\ :ref:`超胞（スーパーセル）<lt-supercell>`\ の並びとして記述することがある。
超胞をとると実空間での並進の単位が大きくなるため、逆空間のブリルアンゾーン（BZ）は逆に小さくなり、
元のバンドがその中に折り返されて現れる。本稿ではまず、折り返しによって波数の数とバンドの本数がどう変わるかを
1次元で導き、3次元へ広げる。そのうえで、単なる記述の変更である折り返しだけでは物理が変わらないこと、
一方で結晶の周期が実際に変わるとギャップが開きうることを説明する。

**前提知識**: :ref:`ブロッホの定理と周期境界条件<blochstheorem>`、:ref:`第1ブリルアンゾーン<first-brillouin-zone>`、
:ref:`超胞<lt-supercell>`。

**学習目標**:

* 超胞のブリルアンゾーンに元のバンドを折り返し、波数の数とバンドの本数の関係を示す。
* 折り返されたバンドの交点でギャップが開かない理由と、周期が実際に変わるとギャップが開きうる理由を説明する。

.. _pbc-band-folding:

1次元の超胞での折り返し
------------------------

1次元で、長さ :math:`Ma` の超胞を単位にとると、並進の単位も :math:`Ma` になるので、
状態は並進 :math:`Ma` に対する位相 :math:`e^{iKMa}` で分類されるようになる。元の波数 :math:`k` の状態は、
並進 :math:`Ma` に対して位相 :math:`e^{ikMa}` だけ変わるので、超胞の波数 :math:`K` は

.. math::
   :label: pbc-folding

   K\equiv k\pmod{\frac{2\pi}{Ma}},\qquad
   k\equiv K+\frac{2\pi}{Ma}\,j\pmod{\frac{2\pi}{a}}
   \quad(j=0,1,\ldots,M-1)

で与えられる。超胞のBZ :math:`-\pi/(Ma)<K\le\pi/(Ma)` の幅は元のBZの :math:`1/M` になるが、
式 :eq:`pbc-folding` の2つ目の関係から、1つの超胞の波数 :math:`K` に対して元の波数 :math:`k` が :math:`M` 個対応する。
そのため、元の1本のバンド :math:`\varepsilon(k)` は、超胞のBZでは
:math:`\varepsilon_j(K)=\varepsilon(K+2\pi j/(Ma))` という :math:`M` 本のバンドとして現れる。
これを\ **バンドの折り返し**\ （フォールディング）という。

有限の結晶で状態の数を数えると、:math:`N` が :math:`M` の倍数なら :math:`N` 個の単位胞は :math:`N/M` 個の
超胞にまとめられる。式 :eq:`pbc-allowed` から許される :math:`K` は :math:`N/M` 個である。
:numref:`fig-pbc-folding` のように、:math:`N=12` の結晶を :math:`2a`\ 、 :math:`3a` のセルで記述すると、
波数の個数は12個から6個、4個へと減る一方、各波数でのバンドの本数は2本、3本に増える。
そのため、状態の総数（波数の数 × バンドの本数）は12のまま変わらない。

.. figure:: images/pbc_band_folding.svg
   :name: fig-pbc-folding
   :width: 100%

   :math:`N=12` の1次元の結晶の状態（青い点）を、単位胞 :math:`a` （左）、 :math:`2a` の
   超胞（中）、 :math:`3a` の超胞（右）で記述したもの。灰色の曲線は模型の
   バンド :math:`-\cos ka` と、それをセルのBZに折り返したもの。点の数はどれも12個で、BZの境界や
   バンドの交点で重なった点は2つの状態を表す。横軸の幅は、それぞれのセルのBZの幅に比例させた。

.. |three-dimensional-folding| replace:: 3次元の超胞での折り返し

|three-dimensional-folding|
---------------------------

3次元では、\ :ref:`超胞の格子行列<lt-supercell>`\ を整数行列 :math:`M` を用いて :math:`A_\mathrm{sup}=AM` と書くことができる。
超胞の体積は :math:`|\det M|` 倍に、BZの体積は :math:`1/|\det M|` 倍になり、
元の波数 :math:`\boldsymbol k` は超胞の逆格子ベクトル
:math:`\boldsymbol G_\mathrm{sup}` だけずらして小さなBZに折り返される
（:math:`\boldsymbol K=\boldsymbol k-\boldsymbol G_\mathrm{sup}`\ ）。1つの :math:`\boldsymbol K` に
元の :math:`|\det M|` 個の波数が対応し、バンドの本数は :math:`|\det M|` 倍になる。

.. _pbc-folding-meaning:

折り返しの意味
--------------

折り返しは、同じ結晶をどの大きさのセルで記述するかという見方の違いにすぎず、それだけでは物理は何も
変わらない。実際、:numref:`fig-pbc-folding` で折り返されたバンドはBZの境界や内部で交わったり
接したりするが、ギャップは開かない。元の単位胞の周期 :math:`a` が保たれているかぎり、折り返された
バンドどうしは元の並進 :math:`a` に対して異なる性質を持ち、互いに混ざらないからである。

一方、原子の変位などで結晶の周期が実際に :math:`Ma` に変わると、元の並進 :math:`a` の対称性が
失われ、同じ :math:`K` に折り返されたバンドどうしが混ざる。このとき、折り返されたバンドの交点で
ギャップが開きうる。\ :ref:`SSH模型<tb-ssh>`\ では、1次元鎖の隣り合う結合の強さが交互に変わって
周期が :math:`2a` になると、:math:`K=\pm\pi/(2a)` でギャップが開く。周期を変える変位が小さいときには、超胞の
バンドが元のバンドを折り返した形にどれだけ近いかを調べることで、変化の効果を読み取れる。

実際の数値計算では、超胞をとるとバンドの本数が増える一方でBZが小さくなる。そのため、逆空間で同じ細かさの
サンプリングを保ってBZ積分を行う場合、必要な\ :ref:`k点メッシュの分割数<kpoint-meshes>`\ は少なくてすむ。

.. _pbc-related:

関連資料
--------

* :ref:`blochstheorem`
* :ref:`brillouinzone`
* :ref:`lt-cell-transform`
* :ref:`tightbinding`
* :ref:`kpoint_sampling`

.. _pbc-references:

参考文献
--------

* N. W. Ashcroft and N. D. Mermin, *Solid State Physics* (Holt, Rinehart and
  Winston, 1976), Chap. 8.

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
