.. _crystal-directions-planes:

==================
結晶の方向と格子面
==================

結晶の向きを指定するときには、格子ベクトルに沿った方向を表す\ **方向指数**\ :math:`[uvw]` と、
格子点を含む平行な面の組を表す\ **Miller指数**\ :math:`(hkl)` を用いる。
ここでは両者を定義したうえで、格子面の法線が逆格子ベクトルの向きと一致し、
隣り合う面の間隔が逆格子ベクトルの長さから決まることを示す。
また、同じ指数であっても、方向と面法線は一般には平行にならないことを確認する。

**前提知識**: :ref:`格子行列<lattice-translations>` :math:`A`、
:ref:`計量行列<lattice-metric>` :math:`g`、:ref:`逆格子<reciprocal-lattice>` :math:`B`。

**学習目標**:

* 方向指数とMiller指数を定義し、格子面の組の法線が逆格子ベクトルの向きになることを示せる。
* 面間隔を逆格子ベクトルの長さから求め、指数の共通因子が何を表すかを説明できる。
* 同じ指数の方向と面法線が平行になる条件を、計量行列を用いて判定できる。

この記事では、特に断らない限り :math:`A` を基本並進ベクトルの組とする。

.. _crystal-direction-index:

結晶方向と方向指数
------------------

ゼロでない格子ベクトル :math:`\boldsymbol R=A\boldsymbol u`\ （:math:`\boldsymbol u=(u,v,w)^\top\in\mathbb Z^3`）の向きを\ **結晶方向**\ と呼び、角括弧を用いて :math:`[uvw]` と書く。
負の成分は数字の上にバーを付けて、:math:`[1\bar10]` のように表記する。

向きだけを指定するときは、成分を共通因子で割って互いに素な整数にそろえる。
例えば :math:`[220]` と :math:`[110]` は同じ向きを指す。
互いに素な指数 :math:`[uvw]` に対応する :math:`A\boldsymbol u` は、原点からその向きに進んで最初に到達する格子点を指すベクトルである。

なお、方向指数は格子基底に対する係数なので、空間的に同じ向きであっても、基底を取り替えれば指数の値は変わる。
その変換則は\ :ref:`方向と面の指数の変換<lt-index-transform>`\ で扱う。

.. _lattice-planes-miller:

格子面とMiller指数
------------------

互いに素な整数の組 :math:`\boldsymbol h=(h,k,l)^\top` をとり、逆格子ベクトル :math:`\boldsymbol G=B\boldsymbol h` を用いて、位置 :math:`\boldsymbol r` が

.. math::
   :label: lattice-plane-family

   \boldsymbol G\cdot\boldsymbol r=2\pi m\qquad(m\in\mathbb Z)

を満たす点の集合を考える。:math:`m` を一つ固定すると :math:`\boldsymbol G` に垂直な1枚の平面が定まり、:math:`m` を整数全体で動かすと互いに平行な面の組が得られる。
格子点 :math:`\boldsymbol R=A\boldsymbol n`\ （:math:`\boldsymbol n\in\mathbb Z^3`）では、式\ :eq:`abortho`\ より
:math:`\boldsymbol G\cdot\boldsymbol R=2\pi\,\boldsymbol h^\top\boldsymbol n=2\pi(hn_1+kn_2+ln_3)` となる。
:math:`\boldsymbol h^\top\boldsymbol n` は必ず整数なので、どの格子点もいずれかの面の上に乗る。
さらに、:math:`h,k,l` が互いに素であれば :math:`\boldsymbol h^\top\boldsymbol n=1` を満たす整数ベクトル :math:`\boldsymbol n` が存在し、その :math:`m` 倍をとればすべての :math:`m` の面に格子点が乗ることが分かる。
このように、格子点をすべて含み、かつ各面に格子点が並ぶ平行な面の組を\ **格子面**\ と呼び、:math:`\boldsymbol h` を\ **Miller指数**\ として丸括弧で :math:`(hkl)` と書く。

Miller指数は、:math:`m=1` の面が各軸を切る位置（切片）からも読み取れる。
例えば :math:`\boldsymbol a_1` 軸上の点 :math:`\boldsymbol r=x\boldsymbol a_1` では :math:`\boldsymbol G\cdot\boldsymbol r=2\pi hx` なので、面の式は :math:`hx=1` となる。
したがって、:math:`h\ne0` なら交点は :math:`\boldsymbol a_1/h`、:math:`h=0` なら面はこの軸に平行である。
他の2軸でも同様に、指数がゼロでなければ交点はそれぞれ :math:`\boldsymbol a_2/k`、:math:`\boldsymbol a_3/l` になる。
言い換えると、各軸の格子ベクトルを単位にとったときの切片の逆数比を、互いに素な整数にそろえたものがMiller指数である。
例えば :math:`(110)` の :math:`m=1` の面は、第1軸と第2軸をそれぞれ :math:`\boldsymbol a_1`、:math:`\boldsymbol a_2` の先端で切り、第3軸に平行である。

.. _lattice-plane-spacing:

次に、格子面の法線と面間隔を逆格子ベクトルで表す。
式\ :eq:`lattice-plane-family`\ の形から、この面の組は逆格子ベクトル :math:`\boldsymbol G` に垂直である。

法線方向に沿って :math:`m` の面から隣の :math:`m+1` の面まで進むと、内積 :math:`\boldsymbol G\cdot\boldsymbol r` は :math:`2\pi` だけ増える。
この増分は :math:`|\boldsymbol G|` と面間隔 :math:`d_{hkl}` の積に等しいため、

.. math::
   :label: interplanar-spacing

   d_{hkl}=\frac{2\pi}{|\boldsymbol G|},\qquad
   \frac1{d_{hkl}^2}=\boldsymbol h^\top g^{-1}\boldsymbol h

が得られる。2つ目の式は、式\ :eq:`lattice-metric-volume`\ の :math:`g=A^\top A` を用いて
:math:`B^\top B=4\pi^2A^{-1}A^{-\top}=4\pi^2g^{-1}` と書けることから従う。
この式から分かるように、面間隔は格子定数だけで決まる。
例えば、単純立方格子の立方基本胞では :math:`g=a^2I` なので :math:`d_{hkl}=a/\sqrt{h^2+k^2+l^2}` となり、:math:`d_{111}=a/\sqrt3` である。
なお、\ :numref:`fig-lattice-reciprocal-vectors`\ に示した平行線は、二次元における :math:`(10)` の格子面にあたる。

.. _index-common-factor:

指数の共通因子
--------------

指数に共通因子がある場合でも、式\ :eq:`lattice-plane-family`\ は平行な面の組を表す。
例えば基本単位胞の基底では、:math:`(100)` の面は格子点 :math:`A\boldsymbol n` のうち :math:`n_1=m` のものを含むのに対し、
:math:`(200)` の面の組は、これらの面（式\ :eq:`lattice-plane-family`\ で :math:`m` が偶数の面）に加えて、隣り合う面の中間（:math:`m` が奇数の面）にも面をもつ。
基本単位胞では格子点の係数 :math:`\boldsymbol n` が整数に限られ、:math:`\boldsymbol h^\top\boldsymbol n=2n_1` は偶数なので、中間の面には格子点が乗らない。
このように指数を2倍にすると、法線の向きは変わらないまま :math:`\boldsymbol G=B\boldsymbol h` の長さが2倍、面間隔が半分になる。
法線の向きだけを考えるなら :math:`(200)` を :math:`(100)` と約分して差し支えないが、回折では逆格子ベクトルそのものを指定するため、この二つは異なる反射を表す。

一方、中心並進のある慣用単位胞では、互いに素な指数を選んでも、その面の組にすべての格子点が乗るとは限らない。
例えば面心立方格子（FCC）の一辺 :math:`a` の慣用単位胞では、\ :ref:`面心並進<centring-translation>`\ があるため、
格子点を慣用単位胞の辺の係数で表すと、第1軸の係数は整数と半整数の両方をとる。
:math:`(100)_{\rm c}` の面は第1軸の係数が整数 :math:`m` の位置にあるので、係数が :math:`1/2` の面心の格子点を含まない。
すべての格子点を含む面の組は、面間隔が :math:`a/2` の :math:`(200)_{\rm c}` である。
これは、\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で確認したとおり、
:math:`B_{\rm c}(1,0,0)^\top` が逆格子ベクトルにならず、:math:`B_{\rm c}(2,0,0)^\top` が逆格子ベクトルになることと対応している。

.. _direction-and-plane-normal:

方向と面法線が平行になる条件
----------------------------

同じ指数 :math:`\boldsymbol u=(u,v,w)^\top` を用いても、結晶方向 :math:`[uvw]` は :math:`A\boldsymbol u`、格子面 :math:`(uvw)` の法線は :math:`B\boldsymbol u` である。
ここで :math:`g=A^\top A` から得られる :math:`B=2\pi A^{-\top}=2\pi AG^{-1}` の関係を使うと、両者が平行かどうかは、共通の正則行列 :math:`A` を取り除いて
:math:`\boldsymbol u` と :math:`g^{-1}\boldsymbol u` が比例するかどうかで判定できる。
これは、\ :math:`\boldsymbol u` が計量行列 :math:`g` の固有ベクトルであることと同値である。

立方晶の直交慣用基底では :math:`g\propto I` となるため、どの指数を選んでも同じ指数の方向と面法線が平行になる。
また、:math:`g\not\propto I` の基底であっても、指数が :math:`g` の固有ベクトルになっていれば平行になる。
したがって、両者が平行になるかどうかは晶系名だけでは決まらず、基底と指数の組み合わせによって決まる。

:numref:`fig-crystal-direction-and-plane-normal`\ に二次元の例を示す。
横方向の :math:`[10]` を固定したまま基底のもう一方を傾けると、:math:`(10)` の面の向きと、それに垂直な法線 :math:`\boldsymbol G_{10}` の向きが変わることが分かる。

.. figure:: images/crystal_direction_and_plane_normal.svg
   :name: fig-crystal-direction-and-plane-normal
   :alt: 正方格子では方向[10]と(10)の法線が平行。斜めの基底では方向[10]は右を向き、法線は斜め下を向く。
   :width: 100%
   :align: center

   灰色の破線は :math:`(10)` にあたる線、:math:`\boldsymbol G_{10}` はその法線を表す。
   :math:`[10]` の矢印は格子ベクトル :math:`\boldsymbol a_1` の全長で描き、
   法線の長さは模式的に示した。

参考文献
--------

* IUCr, *International Tables for Crystallography*, Vol. A (2006), `§1.1.4 <https://it.iucr.org/Ab/ch1o1v0001/sec1o1o4.pdf>`__.
