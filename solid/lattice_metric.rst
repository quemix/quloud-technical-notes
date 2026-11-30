.. _lattice-parameters:

==============
格子定数と計量
==============

単位胞の3辺の長さと3つの角が分かれば、結晶が空間でどちらを向いていても、格子ベクトルを基底として表したベクトルの長さや、ベクトルどうしの角度を求められる。
この6つの格子定数を内積の形でひとまとめにしたものが\ **計量行列**\ である。
ここでは、計量行列を用いて長さ・角度・体積を求める方法を学び、さらに胞の向きを一つ定めて、
格子定数から直交座標の格子ベクトルを組み立てる手順を確認する。

**前提知識**: :ref:`格子行列<lattice-translations>` :math:`A`。

**学習目標**:

* 格子定数から計量行列を組み立て、格子基底の成分で表したベクトルの長さ・ベクトルどうしの角度・胞の体積を求められるようになる。
* 格子ベクトルの9つの直交座標成分に含まれる自由度を、胞の形と大きさを決める6自由度と、空間での向きを決める3自由度に分けて説明できる。
* 格子定数から、直交座標における格子ベクトルの成分を求められる。

.. _lattice-metric:

格子定数と計量行列
------------------

単位胞の3辺の長さ :math:`a,b,c` と、各辺のなす角 :math:`\alpha,\beta,\gamma` を合わせて\ **格子定数**\ と呼ぶ。
角度は、辺の組ごとに :math:`\alpha=\angle(\boldsymbol a_2,\boldsymbol a_3)`、:math:`\beta=\angle(\boldsymbol a_3,\boldsymbol a_1)`、:math:`\gamma=\angle(\boldsymbol a_1,\boldsymbol a_2)` と定める。

格子ベクトルを基底として、成分 :math:`\boldsymbol u=(u_1,u_2,u_3)^\top` をもつベクトル :math:`A\boldsymbol u=u_1\boldsymbol a_1+u_2\boldsymbol a_2+u_3\boldsymbol a_3` を考える。
格子ベクトルなら :math:`\boldsymbol u` は整数の組だが、一般には実数でよい。
このベクトルの長さを :math:`d` とし、その2乗を内積で書き下すと

.. math::
  d^2=|A\boldsymbol u|^2=\boldsymbol u^\top A^\top A\,\boldsymbol u
  =\boldsymbol u^\top g\,\boldsymbol u

となる。ここで現れた行列 :math:`g` が、格子ベクトルどうしの内積を並べた\ **計量行列（metric tensor）**\ である。
単位胞の体積を :math:`V` とすると、計量行列と体積は次のように表せる。

.. math::
  g=A^\top A,\qquad g_{ij}=\boldsymbol a_i\cdot\boldsymbol a_j,
  \qquad V=|\det A|=\sqrt{\det g}
  :label: lattice-metric-volume

計量行列 :math:`g` の対角成分は各辺の長さの2乗、非対角成分は2辺の長さとその間の角の余弦の積になっている。

この計量行列を使うと、長さだけでなく角度も計算できる。
一般に、格子基底の成分で表した二つのベクトル :math:`A\boldsymbol u,\ A\boldsymbol v` の内積は
:math:`(A\boldsymbol u)\cdot(A\boldsymbol v)=\boldsymbol u^\top g\boldsymbol v` となる。
したがって、どちらのベクトルも長さがゼロでなければ、この内積を両者の長さの積で割ることで、なす角の余弦が得られる。
単位胞内の原子どうしの距離と結合角も同じ式で求まる。その使い方は\ :ref:`原子間距離と結合角<interatomic-distance>`\ で扱う。

また、体積の式 :math:`V=\sqrt{\det g}` は、行列式の性質 :math:`\det g=\det(A^\top A)=(\det A)^2` から直接導かれる。
なお、どの胞の体積が得られるかは :math:`A` の選び方で決まり、慣用単位胞の辺を並べた行列を使えば慣用単位胞の体積が求まる。

.. _lattice-dof:

格子ベクトルの独立な成分
------------------------

3本の格子ベクトル（式\ :eq:`avec`）は、直交座標で表すと合わせて9つの成分をもつ。
このうち、胞の形と大きさを決めるのは6つの格子定数であり、残りの3自由度は「格子全体を空間のどの向きに置くか」に対応する。
なお、原点を平行移動しても辺のベクトル自体は変わらないため、原点の位置はこの9成分には含まれない。

結晶構造データの国際的な標準形式であるCIF（Crystallographic Information File）では、これら6つの格子定数を次のように記録する。

.. code-block::

  _cell_length_a   3.84928
  _cell_length_b   3.84928
  _cell_length_c   3.84928
  _cell_angle_alpha   60.00000
  _cell_angle_beta    60.00000
  _cell_angle_gamma   60.00000

最初の3項目が辺の長さ、後の3項目が辺どうしの角度である。
格子ベクトルの成分（式\ :eq:`avec`）が与えられているとき、6つの格子定数は次のように計算できる。

.. math::
  a = \|\boldsymbol{a}_1\|
  , \quad
  b = \|\boldsymbol{a}_2\|
  , \quad
  c = \|\boldsymbol{a}_3\|

.. math::
  \begin{aligned}
  \alpha &= \arccos\left(\frac{\boldsymbol{a}_2\cdot\boldsymbol{a}_3}{\|\boldsymbol{a}_2\|\|\boldsymbol{a}_3\|}\right),\\
  \beta &= \arccos\left(\frac{\boldsymbol{a}_3\cdot\boldsymbol{a}_1}{\|\boldsymbol{a}_3\|\|\boldsymbol{a}_1\|}\right),\\
  \gamma &= \arccos\left(\frac{\boldsymbol{a}_1\cdot\boldsymbol{a}_2}{\|\boldsymbol{a}_1\|\|\boldsymbol{a}_2\|}\right).
  \end{aligned}
  :label: len_and_ang

逆に、6つの格子定数から計量行列 :eq:`lattice-metric-volume` を書き下すと、

.. math::
  g=
  \begin{pmatrix}
  a^2 & ab\cos\gamma & ac\cos\beta \\
  ab\cos\gamma & b^2 & bc\cos\alpha \\
  ac\cos\beta & bc\cos\alpha & c^2
  \end{pmatrix}

と一意に決まる。
ここで、格子全体を回転させて :math:`QA` としても（:math:`Q` は回転を表す直交行列）、
:math:`(QA)^\top QA=A^\top A=g` となり同じ計量行列を与える。
つまり、\ :math:`g`\ （および格子定数）の情報だけでは空間での向きまでは決まらず、これが先ほど除いた3自由度に当たる。
したがって、格子定数から直交座標の格子ベクトルを組み立てるには、次に述べるように\ :ref:`軸の向きを一つ選ぶ<cell-parameters-cartesian>`\ 必要がある。

.. _cell-parameters-cartesian:

格子定数から格子ベクトルを求める
--------------------------------

格子定数から直交座標の成分を求めるには、まず空間に対する軸の向きを1つ固定する。
ここでは代表的な取り方として、:math:`\boldsymbol a=\boldsymbol a_1` を正の :math:`x` 軸に沿わせ、
:math:`\boldsymbol b=\boldsymbol a_2` を :math:`xy` 面の :math:`y>0` の側に置く。
さらに、右手系になるように :math:`\boldsymbol c=\boldsymbol a_3` の :math:`z` 成分を正にとると、各ベクトルの成分は次のように表せる。

.. math::

   \begin{aligned}
   \boldsymbol a&=(a,0,0),\\
   \boldsymbol b&=(b\cos\gamma,b\sin\gamma,0),\\
   c_x&=c\cos\beta,\\
   c_y&=c\frac{\cos\alpha-\cos\beta\cos\gamma}{\sin\gamma},\\
   \boldsymbol c&=(c_x,c_y,c_z),\qquad
   c_z=\sqrt{c^2-c_x^2-c_y^2}>0.
   \end{aligned}

:math:`\boldsymbol c` の各成分は、次の順に内積と長さの条件から決まる。

1. :math:`\boldsymbol a\cdot\boldsymbol c=ac\cos\beta` より、:math:`c_x` が決まる。
2. :math:`\boldsymbol b\cdot\boldsymbol c=b\cos\gamma\,c_x+b\sin\gamma\,c_y=bc\cos\alpha` にこの :math:`c_x` を代入すると、:math:`c_y` が求まる。
3. 辺の長さ :math:`c` と右手系の条件（:math:`c_z>0`）から、残る :math:`c_z` が決まる。

なお、この座標の取り方は、単位胞の体積がゼロでなく :math:`\sin\gamma\ne0` であることを仮定している。
また、ここで得られるのは与えられた格子定数と両立する配置の一つにすぎず、結晶の絶対方位を知るには格子定数だけでは足りない。
