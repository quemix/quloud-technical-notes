.. _lattice:

==============
格子と単位胞
==============

結晶の周期的な構造を記述する第一歩として、結晶を「格子」と「単位構造」に分けて捉え、
格子を基本並進ベクトルで表す方法を導入する。続いて、空間を繰り返す単位となる「単位胞」の
選び方と、単位胞内の位置を表す「分率座標」を学ぶ。最後に、対称性を見やすくするために用いる
慣用単位胞と、それに付随する「中心並進」を扱う。

`動画で見る：格子と単位胞（1分16秒） <https://d2u101a0l0818t.cloudfront.net/Quloud_%E6%A0%BC%E5%AD%90%E3%81%A8%E5%8D%98%E4%BD%8D%E8%83%9E_%E5%9B%B3%E8%A7%A3%E6%94%B9%E8%A8%82%E7%89%88.mp4>`_

**前提知識**: 3次元のベクトルと行列の演算。

**学習目標**:

* 結晶を格子と単位構造に分け、格子を基本並進ベクトルと格子行列で表せるようになる。
* 基本単位胞と慣用単位胞の違いを、胞に含まれる格子点の数から説明できる。
* 分率座標とCartesian座標を、格子行列を使って相互に変換できる。
* 慣用単位胞の中心並進を理解し、BCCとFCCの格子点の位置を挙げられる。

.. _lattice-points:

格子と格子点
------------

空間に並ぶ離散的な点の集合のうち、\ **任意の二点を結ぶベクトルだけ全体を平行移動しても、元の集合とぴったり重なるもの**\ を
格子（並進格子、lattice）と呼び、その各点を格子点（lattice point）という。
:numref:`fig-lattice-points-motif`\ の上段では、どの格子点を出発点にしても、同じベクトルだけ移動すると
必ず別の格子点に重なることが分かる。

なお、周期的に並ぶ点の集合がすべて格子になるわけではない。図の中段のように、点の間隔が
「短・長」と交互に並ぶ一次元配列を考える。隣り合う二点の短い間隔だけ全体を右にずらすと、
元の点に重ならない点が現れるため、この点の配列そのものは格子ではない。
このような場合は、「短・長」のひと組分を格子点の間隔にとり、各格子点を基準に同じ二点を配置することで、
元の配列を表現できる。

結晶構造も同様に、格子の各格子点を基準として同じ原子配置を繰り返すことで表す。この繰り返しの単位となる原子配置を
単位構造（motif）と呼ぶ。ここで注意したいのは、\ **格子点はあくまで繰り返しの基準点であり、原子の位置と一致するとは限らない**\ 点である。
図の下段では、黒丸で示した格子点が二つの原子の間に置かれている。したがって、結晶構造を完全に指定するには、
「格子」の情報に加えて、「単位構造をつくる原子の種類」と「格子点に対する各原子の位置」が必要になる。

.. figure:: images/lattice_points_and_motif.svg
   :name: fig-lattice-points-motif
   :alt: 上段は格子点どうしを結ぶ横向きと斜めの並進。中段は短い間隔だけ移すと一部のみ、短・長の一組分だけ移すと全体が重なる一次元配列。下段は二原子の間に格子点を置いた単位構造。
   :width: 100%
   :align: center

   上段では、横向きの実線の矢印どうし、斜めの破線の矢印どうしが、それぞれ同じ並進を表す。
   中段は元の配列と、移動量の異なる二つの配列を比べたもの。縦の点線は重なる点を結び、
   白抜きの丸は、移動後に元の点と重ならない点を表す。
   下段の黒丸は格子点、青いひし形と茶色の四角は原子で、破線の枠は格子点一つと
   その単位構造を囲む。

.. _lattice-translations:

格子並進と基本並進ベクトル
--------------------------

3次元の格子では、互いに独立な3本のベクトル :math:`\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3` を適切に選ぶと、
ある格子点を原点としたとき、すべての格子点を整数 :math:`n_1, n_2, n_3` を用いて
:math:`n_1\boldsymbol a_1+n_2\boldsymbol a_2+n_3\boldsymbol a_3` と過不足なく表せる。
このような3本のベクトルを基本並進ベクトル（primitive translation vectors）と呼び、その組を格子の基底という
（文献によっては、原子の単位構造（basis）を「基底」と呼ぶこともあるため、文脈に応じて混同しないよう注意したい）。

直交座標の成分で書くと、各ベクトルは

.. math::
  \boldsymbol{a}_1 =
  \begin{pmatrix}
  a_{1}^x \\
  a_{1}^y \\
  a_{1}^z
  \end{pmatrix}
  , \quad
  \boldsymbol{a}_2 =
  \begin{pmatrix}
  a_{2}^x \\
  a_{2}^y \\
  a_{2}^z
  \end{pmatrix}
  , \quad
  \boldsymbol{a}_3 =
  \begin{pmatrix}
  a_{3}^x \\
  a_{3}^y \\
  a_{3}^z
  \end{pmatrix}
  :label: avec

である。これらを列ベクトルとして並べた3×3行列

.. math::
  A \equiv
  (\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)
  =
  \begin{pmatrix}
  a_{1}^x & a_{2}^x & a_{3}^x \\
  a_{1}^y & a_{2}^y & a_{3}^y \\
  a_{1}^z & a_{2}^z & a_{3}^z
  \end{pmatrix}
  :label: amat

を格子行列と呼ぶ。:math:`A` を用いれば、格子点の位置ベクトル全体は

.. math::
  \Lambda(A)=\{A\boldsymbol n\mid\boldsymbol n\in\mathbb Z^3\}
  :label: translation-lattice

と簡潔に書ける。:math:`A\boldsymbol n` は格子全体を自分自身に重ねる並進操作そのものも表すため、
格子並進ベクトル（または単に格子ベクトル）と呼ぶ。なお、本ノートでは格子ベクトルを :math:`A` の「列」に並べる規約を採用する。

:ref:`基本並進ベクトルの選び方<lt-primitive-basis>`\ は一意ではない。例えば、
:math:`\boldsymbol a_1,\ \boldsymbol a_1+\boldsymbol a_2,\ \boldsymbol a_3` の組を選んでも、まったく同じ格子を生成できる。

.. _lattice-unit-cells:

基本単位胞と慣用単位胞
----------------------

3本の独立な格子ベクトルを辺とする平行六面体を考え、各辺の整数倍だけ平行移動して並べていくと、
空間を隙間も重なりもなく埋め尽くせる。このように空間を繰り返す単位となる領域を単位胞（unit cell）と呼ぶ。
以下では、平行六面体の単位胞を中心に扱う。

**基本単位胞（primitive cell）**\ は、格子点をちょうど1個だけ含む単位胞である（基本胞、原始胞、原始単位胞ともいう）。
基本並進ベクトルを辺とする平行六面体では、8つの頂点にある格子点がそれぞれ隣接する8つの胞で共有されるため、
胞1つあたり :math:`8\times1/8=1` 個の格子点を含むと数える。基本単位胞の体積は、すべての単位胞の中で最小になる。
なお、平行六面体以外の形をした基本単位胞もあり、Wigner–Seitz胞がその代表例である。
この構成を逆格子に適用したものが、のちに学ぶ\ :ref:`第1ブリルアンゾーン<first-brillouin-zone>`\ である。

一方、\ **慣用単位胞（conventional cell）**\ は、体積の最小性よりも「格子の対称性の分かりやすさ」を優先し、
対称性の高い軸を辺に選んだ単位胞である。
立方格子系の\ :ref:`ブラベー格子型<bravais-lattice-types>`\ である単純立方・体心立方（BCC）・面心立方（FCC）では、
いずれも立方体を慣用単位胞にとる。
それぞれの慣用単位胞に含まれる格子点の数は、単純立方が1個、BCCが2個、FCCが4個である。
単純立方の慣用単位胞は基本単位胞と一致するが、BCCとFCCの慣用単位胞は基本単位胞のそれぞれ2倍、4倍の体積をもつ。
BCCとFCCでは、立方体の頂点から体心や面心の格子点へ向かう移動を、後述する\ :ref:`中心並進<centring-translation>`\ として扱う。

:numref:`fig-centred-rectangular-cells`\ に二次元の例を示す。長方形の慣用単位胞は頂点と中心に格子点をもち、
胞1つあたり格子点2個分を含む。これに対し、ひし形の基本単位胞を選べば、同じ格子を半分の面積で表せる。
三次元のFCCでも同様に、立方体の慣用単位胞と菱面体の基本単位胞が
:numref:`lt-fcc-cell-figure` のように対応する。

.. figure:: images/centred_rectangular_cells.svg
   :name: fig-centred-rectangular-cells
   :alt: 中心付き矩形格子に、格子点2個分を含む長方形と格子点1個分を含むひし形を重ねる。中心並進ベクトルtは長方形の頂点から中心を指す。
   :width: 45%
   :align: center

   実線の長方形は慣用単位胞で、4つの頂点の各4分の1と中心の1個を合わせて、格子点2個分を含む。
   破線のひし形は基本単位胞で、4つの頂点の格子点を内角の割合で分け合い、合わせて格子点1個分を含む。
   矢印 :math:`\boldsymbol t` は長方形の頂点から中心への並進を表す。

.. _coordinates:

格子座標（分率座標）
--------------------

結晶中の任意の位置は、直交座標（Cartesian座標、XYZ座標）の成分

.. math::
  \boldsymbol{r}
  =
  \begin{pmatrix}
  x \\
  y \\
  z
  \end{pmatrix}
  :label: rpos

で表すほかに、格子ベクトルを基底にとって

.. math::
  \boldsymbol{r}
  =
  s_1 \boldsymbol{a}_1 +
  s_2 \boldsymbol{a}_2 +
  s_3 \boldsymbol{a}_3
  :label: rlat

と表すこともできる。このときの係数 :math:`s_i` を格子座標、または分率座標（fractional coordinates）と呼ぶ。
列ベクトル :math:`\boldsymbol{s}=(s_1,s_2,s_3)^\top` にまとめれば、格子行列 :eq:`amat` を用いて
直交座標と分率座標を次のように相互変換できる。

.. math::
  \boldsymbol r=A\boldsymbol s,\qquad
  \boldsymbol s=A^{-1}\boldsymbol r
  :label: fractional-cartesian-matrix

本ノートでは分率座標を列ベクトルで表す。そのため、\ :ref:`格子ベクトルを行に格納するAPI<lt-array-conventions>`\ へ渡す際は、
格子行列を転置して扱う必要がある。

:numref:`fig-lattice-fractional-coordinates`\ は二次元での具体例であり、斜めの基底に沿った二つの成分を
足し合わせて位置を決めている（点線はそれぞれの基底ベクトルに平行である）。

.. figure:: images/lattice_fractional_coordinates.svg
   :name: fig-lattice-fractional-coordinates
   :alt: 斜めに交わる格子ベクトルa1、a2を辺とする平行四辺形。a1の半分とa2の4分の3を足した位置を点で示す。
   :width: 90%
   :align: center

   二次元の例。矢印 :math:`\boldsymbol r` の終点は、分率座標 :math:`(1/2,3/4)` にある。

結晶の周期性により、格子ベクトルだけ離れた点どうしは物理的に同等である。そのため、同等な点の中から
単位胞内の代表点を1つだけ選ぶときは、\ :math:`s_i` の範囲を

.. math::
  0 \leq s_i < 1
  :label: alpha

という半開区間にとる。\ :math:`s_i = 1` の点は :math:`s_i = 0` の点から :math:`\boldsymbol a_i` だけずれた同等な点にあたるため、
重複を避ける目的で範囲から除いている。

なお、分率座標の数値は「どの単位胞の辺を基準にするか」によって変わる。:math:`A` の代わりに慣用単位胞の辺を並べた行列を使えば、
慣用単位胞を基準とした分率座標が得られる。

.. _centring-translation:

中心並進
--------

BCC格子の立方慣用単位胞には、8つの頂点だけでなく体心にも格子点がある。慣用単位胞の辺を :math:`\boldsymbol c_1,\boldsymbol c_2,\boldsymbol c_3` とすると、
頂点から体心へ向かうベクトル

.. math::
  \boldsymbol t=\tfrac12(\boldsymbol c_1+\boldsymbol c_2+\boldsymbol c_3)

も格子ベクトルであり、この並進によって格子全体は自分自身に重なる。しかし、:math:`\boldsymbol t` は :math:`\boldsymbol c_i` の整数結合では表せない。
このように、\ **慣用単位胞の辺の整数結合だけでは表せない格子並進**\ を中心並進（centring translation）と呼ぶ。

慣用単位胞の格子行列を :math:`A_{\rm c}=(\boldsymbol c_1,\boldsymbol c_2,\boldsymbol c_3)` とし、原点と中心並進を慣用単位胞の分率座標で表した集合を :math:`T` とすれば、
格子点全体は

.. math::
  \Lambda=\{A_{\rm c}(\boldsymbol n+\boldsymbol\tau)\mid\boldsymbol n\in\mathbb Z^3,\ \boldsymbol\tau\in T\}
  :label: centred-lattice

と書ける。具体的な :math:`T` は次の通りである。

* **BCC**: :math:`T=\{(0,0,0),\ (1/2,1/2,1/2)\}` （体心並進が1つ）
* **FCC**: :math:`T=\{(0,0,0),\ (0,1/2,1/2),\ (1/2,0,1/2),\ (1/2,1/2,0)\}` （面心並進が3つ）

この :math:`T` の要素数が、慣用単位胞に含まれる格子点の数と一致する。
慣用単位胞の辺だけを並進とみなすと中心の格子点を見落としてしまうが、基本並進ベクトルを選び直せば式 :eq:`translation-lattice` の形に戻るため、
基本単位胞で考える限りは中心並進を別に扱う必要はない。

二次元では :numref:`fig-centred-rectangular-cells` のように、長方形の頂点から中心への並進を加えると、
頂点の並びと中心の並びが互いに入れ替わり、格子全体が元の配置に重なる。

最後に重要な注意点として、\ **中心並進はあくまで格子点についての性質**\ である。
単位胞の中心に原子があるだけでは中心並進とはいえず、その並進によって結晶構造全体（原子の種類も含めて）が
自分自身に重ならなければならない。例えばCsCl型構造では、立方体の頂点にCs、体心にClが配置されている。
頂点から体心へ並進するとCsの位置にClが移ってしまい結晶構造が保たれないため、この構造はBCCではなく\ **単純立方格子**\ に分類される。

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
