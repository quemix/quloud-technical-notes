.. _temperature:

==============================
温度の計算
==============================

分子動力学（MD）では、粒子の運動エネルギーから各時刻の瞬間温度を求める。
温度の設定値が一定でも、瞬間温度は時間とともに揺らぐ。
その揺らぎの大きさは、運動エネルギーを足し合わせる粒子の数によって変わる。

**前提知識**: 古典力学の運動量と運動エネルギー、平均値と分散、ガウス積分。

**学習目標**:

* 平均運動エネルギーと温度の関係を導き、瞬間の温度の相対的な揺らぎを粒子数で表す。
* 同じ導出を調和振動子に適用し、等分配の法則から古典論の比熱を説明する。

-------------------------------
平均運動エネルギーと温度
-------------------------------

3次元空間を運動する\ :math:`N`\ 個の古典粒子を考える。粒子\ :math:`i`\ の質量を\ :math:`m_i`、
運動量を\ :math:`\boldsymbol p_i`\ とすると、系の運動エネルギーは

.. math::
    T_{\rm kin} \equiv \sum_{i=1}^{N} \frac{\boldsymbol{p}^2_i}{2m_i}
    :label: temp1

である。ポテンシャルエネルギー\ :math:`V_{\rm pot}`\ は各粒子の座標\ :math:`\boldsymbol r_i`\ だけに依存するとする。
ハミルトニアン（全エネルギー）は

.. math::
    H = T_{\rm kin}
    + V_{\rm pot}\left(
    \boldsymbol{r}_1, \boldsymbol{r}_2, \cdots, \boldsymbol{r}_N
    \right)
    :label: temp3

となる。温度\ :math:`T`\ での熱平衡では、各状態の重みは\ :math:`\exp(-\beta H)`\ に比例する。
ここで\ :math:`\beta\equiv1/(kT)`\ であり、\ :math:`k`\ はボルツマン定数である。
古典分配関数\ :math:`Z`\ は、平均をとるときに打ち消し合う定数因子を省くと次の積分になる。

.. math::
    Z
    =
    \int \prod_{i=1}^N d\boldsymbol{r}_i
    \int \prod_{i=1}^N d\boldsymbol{p}_i
    \exp{\left(-\beta H\right)} .
    :label: temp4

運動エネルギーの熱平均は、重み\ :math:`\exp(-\beta H)`\ を掛けて粒子の座標と運動量について積分し、分配関数\ :math:`Z`\ で割ると求まる。
ポテンシャルエネルギーは座標だけに依存するので、粒子\ :math:`j`\ の項では、座標の積分とほかの粒子の運動量の積分が分母と分子で打ち消し合う。
したがって、各粒子の運動エネルギーをその粒子の運動量について別々に平均し、結果を足し合わせればよい。

.. math::
    \left< T_{\rm kin} \right>
    =
    \frac{
    \int \prod_{i=1}^N d\boldsymbol{r}_i
    \int \prod_{i=1}^N d\boldsymbol{p}_i
    \left( \sum_{j=1}^{N} \frac{\boldsymbol{p}^2_j}{2m_j} \right)
    \exp{\left(-\beta H\right)}
    }{Z}
    =
    \sum_{j=1}^{N}
    \frac{
    \int d\boldsymbol{p}_j
    \frac{\boldsymbol{p}^2_j}{2m_j}
    \exp{\left(-\beta \frac{\boldsymbol{p}^2_j}{2m_j} \right)}
    }{\int d\boldsymbol{p}_j\exp{\left(-\beta \frac{\boldsymbol{p}^2_j}{2m_j} \right)}}
    \equiv
    \sum_{j=1}^{N}
    \left< t_{j} \right> .
    :label: temp5

ここで、粒子\ :math:`j`\ の運動エネルギーの平均値を

.. math::
    \left< t_{j} \right>
    =
    \left< \frac{\boldsymbol{p}^2_j}{2m_j} \right>

と書いた。式\ :eq:`temp5`\ の各項の分母は、運動量の3成分についての\ :ref:`ガウス積分<gaussian_intg>`\ である。
質量を\ :math:`m`\ と書くと、

.. math::
    \int d\boldsymbol{p} \exp{\left(-\beta \frac{\boldsymbol{p}^2}{2m} \right)}
    =
    \left( \frac{2m\pi}{\beta} \right)^{3/2}

となる。分母の積分を\ :math:`\beta`\ で微分して符号を反転させると、運動エネルギーが指数関数の前に現れ、分子の積分が得られる。

.. math::
    \int d\boldsymbol{p} \frac{\boldsymbol{p}^2}{2m} \exp{\left(-\beta \frac{\boldsymbol{p}^2}{2m} \right)}
    =
    -\frac{\partial}{\partial\beta}
    \int d\boldsymbol{p} \exp{\left(-\beta \frac{\boldsymbol{p}^2}{2m} \right)}
    =
    \frac{3}{2}\left( \frac{2m\pi}{\beta} \right)^{3/2} \frac{1}{\beta}

分子を分母で割ると質量に依存する因子が消える。どの粒子についても運動エネルギーの平均値は

.. math::
    \left< t_{j} \right>
    =
    \frac{3}{2} kT

となる。これを\ :math:`N`\ 個の粒子について足すと、系の平均運動エネルギーは

.. math::
    \left< T_{\rm kin} \right> = \frac{3N}{2} \frac{1}{\beta} = \frac{3N}{2} kT .
    :label: temp6

となる。式\ :eq:`temp6`\ を温度について解くと、

.. math::
    T = \frac{2}{3k} \frac{\left< T_{\rm kin} \right>}{N}
    :label: temp7-1

となり、粒子1個あたりの平均運動エネルギーから系の温度が求まる。
一方、時刻\ :math:`t`\ の運動エネルギーから、瞬間の温度を

.. math::
    T(t) \equiv \frac{2}{3k} \frac{T_{\rm kin}(t)}{N}
    :label: temp7

と定義する。MDの温度制御にはこの値が使われる。\ :numref:`tempfig1`\ では、瞬間の温度は
計算開始直後に大きく変化し、その後も設定温度のまわりで揺らいでいる。

.. figure:: images/TempLarge.png
  :width: 100%
  :align: center
  :name: tempfig1
  :alt: Fe原子432個の瞬間温度の時系列。初期の変動の後は300 K付近を推移する。

  Fe原子432個、設定温度300 KのMD。横軸は時間（ps）、縦軸は瞬間の温度（K）である。

------------------------------------
温度の揺らぎ
------------------------------------

粒子1個でも、運動エネルギーの熱平均からは温度が求まる。しかし、少数の粒子の運動エネルギーから求めた
瞬間の温度は大きく揺らぐので、1時刻の値から系の温度を読み取るのは難しい。
Fe原子16個の\ :numref:`tempfig2`\ では、同じ300 Kに設定した432個の\ :numref:`tempfig1`\ よりも振れ幅が大きい。

.. figure:: images/TempSmall.png
  :width: 100%
  :align: center
  :name: tempfig2
  :alt: Fe原子16個の瞬間温度の時系列。300 Kの上下に大きく振れる。

  Fe原子16個、設定温度300 KのMD。時間（ps）と瞬間の温度（K）の軸は432個の場合と同じ尺度である。

粒子数と揺らぎの関係は、独立な運動量成分の数から求まる。
式\ :eq:`temp5`\ では、運動エネルギーは、運動量の各成分の2乗に比例する :math:`3N`\ 個の独立な項の和である。
1成分の運動エネルギーの分散は\ :math:`(kT)^2/2`\ である。
各成分が独立なので分散も足し合わせられ、和の分散は\ :math:`3N(kT)^2/2`\ になる。
瞬間温度は運動エネルギーに比例するため、相対的な揺らぎ（標準偏差を平均値で割った量）は両者で等しい。
式\ :eq:`temp6`\ の平均値を使うと

.. math::
    \frac{\sqrt{\left< T_{\rm kin}^2 \right> - \left< T_{\rm kin} \right>^2}}{\left< T_{\rm kin} \right>}
    =
    \sqrt{\frac{2}{3N}}
    :label: temp9

となる。相対的な揺らぎは粒子数の平方根に反比例するので、多数の粒子から求めた瞬間の温度は平均値の近くに集中する。
重心運動の自由度を除いた場合の粒子数ごとの値は、\ :secref:`分子動力学法の事例<md-temperature-example>`\ にある。


------------------------------------
エネルギー等分配の法則
------------------------------------

運動量の各成分と同じ計算は、座標にも使える。ハミルトニアンに、ある成分\ :math:`x`\ の2乗に比例する項
:math:`ax^2`\ があり、\ :math:`x`\ がほかの項に現れなければ、式\ :eq:`temp6`\ と同じガウス積分から
この項の平均値は\ :math:`kT/2`\ となる。これがエネルギー等分配の法則である。

各粒子が平衡位置のまわりで調和振動する系では、ポテンシャルエネルギー\ :math:`V_{\rm Harm}`\ も変位の2乗の和で表せる。
粒子どうしが結合していても、基準座標を使えば独立な2乗の項に分けられる。
運動エネルギーとポテンシャルエネルギーにそれぞれ\ :math:`3N`\ 個の項があるとき、全エネルギーの平均は

.. math::
    \left< T_{\rm kin} + V_{\rm Harm}\right> = \left< H \right> = 3NkT
    :label: temp8

となる。振動子1個については、運動エネルギーとポテンシャルエネルギーが平均で\ :math:`kT/2`\ ずつ、
合わせて\ :math:`kT`\ である。格子振動をこのような古典的な調和振動子の集まりとして扱うと、
式\ :eq:`temp8`\ を温度で微分して得られる熱容量は一定で、比熱は温度に依存しない（Dulong–Petitの法則）。
低温の結晶の比熱は、この古典論では説明できない。

------------------------------------
関連資料
------------------------------------

* :ref:`分子動力学法の温度制御<thermostat-barostat>`
* :ref:`気体の圧力と分子の運動<gas-pressure>`
