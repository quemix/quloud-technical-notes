.. _gas-pressure:

気体の圧力と分子の運動
======================

同じ温度の箱に同じ数の気体分子を入れる。軽い分子ほど速く壁に達するのに、希薄な気体の圧力は分子の質量にほとんど依存しない。
この性質が成り立つ理由を、壁が受け取る運動量から導く。さらに分子間に力が働く場合には、壁のない周期セルでも、速度と力から圧力を計算できる。

**前提知識**: :ref:`温度と運動エネルギー<temperature>`、:ref:`統計アンサンブル<statistical-ensembles>`、:ref:`熱浴と圧力浴<thermostat-barostat>`。

**学習目標**:

* 壁との衝突から理想気体の圧力を導き、分子の質量が速さの分布と圧力にどう効くかを説明する。
* 分子動力学（MD）の圧力を運動と力の寄与に分け、自由度の拘束や相互作用の打ち切りによる変化を読む。
* 希薄な気体の圧力のずれを第二ビリアル係数で見積もり、時間平均した圧力の不確かさをブロック平均で評価する。

.. _kinetic-pressure:

壁が受け取る運動量
------------------

一辺 :math:`L`、体積 :math:`V=L^3` の立方体に、質量 :math:`m` の古典粒子が :math:`N` 個あり、互いに力を及ぼさないとする。
粒子が壁で弾性反射すると、速度のうち壁に垂直な成分だけが符号を変える。
:math:`x` 方向の片側の壁が1回の衝突で受け取る運動量の大きさと、その粒子が同じ壁に戻るまでの時間は

.. math::
   :label: gp-wall

   \Delta p_x=2m|v_x|,\qquad \Delta t=2L/|v_x| .

したがって1粒子から壁に働く平均の力は :math:`m v_x^2/L` である。粒子について足し、面積 :math:`L^2` で割ると
:math:`P_x=(N/V)m\langle v_x^2\rangle` になる。ここで山括弧は粒子にわたる平均を表す。
流れのない等方的な気体では、熱平衡で三方向の速度の2乗平均が等しく、

.. math::
   :label: gp-ideal

   P=\frac{N}{3V}m\langle v^2\rangle
     =\frac{N}{V}kT

を得る。最後の等号には\ :ref:`等分配の法則<temperature>`\ を使った。:math:`k` はボルツマン定数、:math:`T` は絶対温度である。
速い粒子ほど1回に渡す運動量が大きく、衝突頻度も高い。速さが2乗で入るのはこのためである。

周期境界の理想気体では、セルの途中に仮想的な面を置ける。時間 :math:`\mathrm dt` に単位面積を横切るのは、
速度成分 :math:`v_x` をもつ粒子のうち、面から :math:`|v_x|\mathrm dt` 以内にある粒子である。
左向きに横切る粒子は負の運動量を左へ運ぶ。右向きと合わせた正味の :math:`x` 運動量の流束は
:math:`(N/V)m\langle v_x^2\rangle` となり、壁で測った圧力と一致する。

.. _maxwell-boltzmann-distribution:

速度の分布と速さの分布
----------------------

温度 :math:`T` の熱平衡では、速度の各成分は平均0、分散 :math:`kT/m` の独立な正規分布に従う。
三成分の確率密度を掛けると速度ベクトルの Maxwell–Boltzmann 分布になる。
速さ :math:`v=|\boldsymbol v|` が :math:`v` から :math:`v+\mathrm dv` の間に入る確率を求めるには、
速度空間で、その速さに対応するすべての向きについて確率密度を足し合わせる [GasMaxwell1860]_。

.. math::
   :label: gp-maxwell

   \begin{aligned}
   f(\boldsymbol v)&=\left(\frac{m}{2\pi kT}\right)^{3/2}
                   e^{-mv^2/(2kT)},\\
   p(v)\,\mathrm dv&=4\pi v^2 f(\boldsymbol v)\,\mathrm dv,\qquad v\ge0 .
   \end{aligned}

速度の一成分の分布は0で最大だが、速さの分布の山は :math:`v>0` にある。球殻の体積に由来する :math:`v^2` のためである。
:math:`p(v)` の最大点、一次モーメント、二次モーメントの平方根を順に求めると、

.. math::
   :label: gp-speeds

   v_{\rm peak}=\sqrt{2kT/m},\quad
   \langle v\rangle=\sqrt{8kT/(\pi m)},\quad
   v_{\rm rms}=\sqrt{3kT/m} .

圧力に結びつくのは最後の二乗平均平方根速度である。同じ温度で質量を4倍にすると、これらの速さはいずれも半分になるが、
式\ :eq:`gp-ideal`\ の :math:`m\langle v^2\rangle` は変わらない。

.. _translational-rotational-equilibration:

分子の並進と回転への熱の分配
----------------------------

分子の飛行速度を測るなら、式\ :eq:`gp-maxwell`\ の質量と速度には分子全体の質量と重心速度を用いる。
各原子の速度には回転や振動も重なる。全原子の運動エネルギーの和が同じでも、並進と回転への分配は異なりうる。
希薄な分子気体では衝突がまれで、並進と回転のエネルギー交換に長い時間がかかる。

:ref:`熱浴で全体の温度を合わせて<global-vs-local-thermostat>`\ も、並進や回転などの各自由度が熱平衡に達したかは分からない。例えば単純な速度の再スケーリングによって
内部運動から集団的な並進・回転へエネルギーが偏る現象を *flying ice cube* と呼ぶ [GasHarvey1998]_。
衝突による緩和の遅さと、熱浴の手法が作る偏りは原因が違う。重心速度の分布と回転の運動エネルギーを別々に見ると、
全体の温度からは見えない偏りを検出できる。確率的な速度再スケーリングでは、\ :ref:`熱浴<thermostat-barostat>`\ が全運動エネルギーを正準分布に従って揺らがせる [MdBussi2007]_。

.. _virial-pressure:

粒子間の力を含むビリアル圧力
----------------------------

相互作用する粒子は、面を横切らなくても面の反対側の粒子に力を及ぼす。その寄与を数えるため、壁のある容器で
位置 :math:`\boldsymbol r_i` と運動量 :math:`\boldsymbol p_i` の内積の和を考える。運動エネルギーを :math:`K` と書くと、

.. math::
   :label: gp-clausius

   \begin{aligned}
   G&=\sum_i\boldsymbol r_i\cdot\boldsymbol p_i,\\
   \dot G&=2K+\sum_i\boldsymbol r_i\cdot\boldsymbol F_i .
   \end{aligned}

定常な束縛系では長時間平均 :math:`\langle\dot G\rangle` が0になる。これがClausiusのビリアル定理である。
粒子に働く力を、壁からの力と粒子間の力に分けて評価する。外向き単位法線を :math:`\boldsymbol n` とすると、
平衡で壁が粒子に及ぼす力は面積要素あたり :math:`-P\boldsymbol n` である。等方的で一様な圧力のもとでは発散定理から

.. math::
   :label: gp-wall-virial

   -P\oint \boldsymbol r\cdot\boldsymbol n\,\mathrm dA
   =-P\int_V \boldsymbol\nabla\cdot\boldsymbol r\,\mathrm dV=-3PV .

対の変位を :math:`\boldsymbol r_{ij}=\boldsymbol r_i-\boldsymbol r_j`、:math:`j` が :math:`i` に及ぼす力を :math:`\boldsymbol F_{ij}` とする。
作用反作用により、1対の寄与は :math:`\boldsymbol r_{ij}\cdot\boldsymbol F_{ij}` になる。
体積一定のMDで用いる瞬間圧力とその平均は

.. math::
   :label: gp-virial

   \begin{aligned}
   W&=\sum_{i<j}\boldsymbol r_{ij}\cdot\boldsymbol F_{ij},\\
   P_{\rm inst}&=\frac{2K+W}{3V},\qquad P=\langle P_{\rm inst}\rangle .
   \end{aligned}

点粒子に運動量の拘束がなければ :math:`2\langle K\rangle=3NkT` である。運動の項が理想気体の圧力を与え、
反発力は :math:`W` を増やし、引力は減らす。NVTでは体積と熱浴の温度を指定し、この圧力を応答として測る。

周期境界で短距離の対力を最も近い周期像との間で計算した場合、ビリアルにもその像への変位を使う。
セルの両端にある粒子が境界越しに近接しているとき、セル内の座標をそのまま引くと、力を掛ける変位ベクトルの大きさも向きも誤る。
最小像の扱いは、例えば立方体なら相互作用の打ち切り距離が辺長の半分より短いことを前提とする。
長距離相互作用や多体力には力の計算法に対応するビリアルが必要である [GasThompson2009]_。

.. _pressure-degrees-of-freedom:

重心運動と結合長の拘束
----------------------

周期セル内の全運動量を0に固定すると、点粒子の独立な運動量成分が三つ減る。
温度の推定に用いる自由度を :math:`f` とすれば

.. math::
   :label: gp-dof

   2\langle K\rangle=fkT,\qquad f=3N-3 .

このとき速度から直接求めた運動の項は :math:`(N-1)kT/V` であり、拘束のない理想気体の :math:`(N-1)/N` 倍になる。
100粒子なら1 %、1000粒子なら0.1 %の差が生じる。有限系の圧力を比べるときは、全運動量をゼロに固定しているか、出力時に補正しているかを確認する。

:ref:`結合長を固定<md-constraints>`\ すると、独立な拘束1本につき運動の自由度が一つ減り、同時に拘束力の寄与がビリアルに加わる。
原子単位で計算するなら拘束力を含めた式\ :eq:`gp-virial`\ を使う。剛体分子ごとに計算する分子ビリアルでは、
分子重心の並進運動と分子間力で圧力を表す。平衡で両者の平均は一致し、相互作用のない剛体分子の圧力は分子数で決まる [RdfAllenTildesley2017]_。

.. _compressibility-factor:

圧縮因子と密度展開
------------------

同じ温度とモル体積 :math:`V_{\rm m}` で実際の圧力が理想気体の何倍になるかを表すのが **圧縮因子** である。
アボガドロ定数を :math:`N_{\rm A}`、気体定数を :math:`R=N_{\rm A}k` とすると、モル密度でのビリアル展開は

.. math::
   :label: gp-z

   Z\equiv\frac{PV_{\rm m}}{RT}
    =1+\frac{B_2(T)}{V_{\rm m}}+\frac{B_3(T)}{V_{\rm m}^2}+\cdots .

:math:`B_2` は体積毎モルの単位をもち、低密度での :math:`Z` の傾きを決める。
:math:`B_2<0` なら同じ温度・体積で圧力は理想値より低い。理想極限での\ :ref:`化学ポテンシャル<chemical-potential>`\ の
圧力依存性は式\ :eq:`thermo-ideal-gas-mu`\ で与えられる。

.. _second-virial-coefficient:

対ポテンシャルから第二ビリアル係数を求める
------------------------------------------

一様な気体の数密度を :math:`\rho=N/V` とする。1粒子を中心とする球殻内の平均粒子数は
:math:`4\pi r^2\rho g(r)\,\mathrm dr` で、:math:`g(r)` は\ :ref:`動径分布関数<radial-distribution-function>`\ である。
球対称な対ポテンシャル :math:`u(r)` に対して :math:`\boldsymbol r_{ij}\cdot\boldsymbol F_{ij}=-r u'(r)`。
式\ :eq:`gp-virial`\ の対の和に球殻内の粒子数を入れ、各対を二度数えた分を2で割ると、熱力学極限で

.. math::
   :label: gp-rdf

   P=\rho kT-\frac{2\pi\rho^2}{3}\int_0^\infty r^3 u'(r) g(r)\,\mathrm dr .

希薄な極限で一対の距離分布を決めるのは、その対自身のボルツマン因子 :math:`g(r)\to e^{-u(r)/(kT)}` である。
:math:`h(r)=e^{-u(r)/(kT)}-1` とおくと :math:`u'e^{-u/(kT)}=-kT h'` になる。
:math:`r^3 h(r)` が両端で0なら部分積分でき、:math:`\int r^3h'\,\mathrm dr=-3\int r^2h\,\mathrm dr` である。
:math:`\rho=N_{\rm A}/V_{\rm m}` を使って式\ :eq:`gp-z`\ の係数を読むと、

.. math::
   :label: gp-b2

   B_2(T)=-2\pi N_{\rm A}\int_0^\infty
   \left(e^{-u(r)/(kT)}-1\right) r^2\,\mathrm dr .

近距離の反発はこの係数に正、外側の引力は負の寄与を与える。両者が打ち消し合い、 :math:`B_2=0` となる温度をBoyle温度という。
Boyle温度でも、密度が高くなれば式\ :eq:`gp-z`\ の高次項が効いてくる。

.. _block-average:

時間相関とブロック平均の標準誤差
--------------------------------

希薄な点粒子気体のNVT計算では、相互作用が弱いと瞬間圧力の主な揺らぎは運動エネルギーから来る。
同じ熱浴の影響や粒子配置が続くと、等間隔で記録した圧力の隣り合う値は相関する。
平衡化後の定常な時系列に :math:`n` 個の値があり、分散を :math:`s_P^2`、:math:`j` 個隔てた時刻の規格化自己相関を :math:`c_j` とする。
平均の分散は全時刻対の共分散の和であり、

.. math::
   :label: gp-sem

   \mathrm{Var}(\bar P)=\frac{s_P^2}{n}
   \left[1+2\sum_{j=1}^{n-1}(1-j/n)c_j\right] .

正の相関が続けば、独立標本数は実際に保存した個数より少ない。角括弧で :math:`n` を割ったものが有効な独立標本数である。

ブロック平均はこの相関和を直接推定せずに標準誤差を求める方法である [MdFlyvbjerg1989]_。
測定区間を長さ :math:`b` の重ならない :math:`M` 個のブロックに分け、各平均 :math:`p_\ell` から

.. math::
   :label: gp-blocks

   \bar P=\frac1M\sum_{\ell=1}^M p_\ell,\qquad
   \mathrm{SE}(\bar P)\simeq
   \sqrt{\frac{\sum_{\ell=1}^M(p_\ell-\bar P)^2}{M(M-1)}} .

保存間隔を :math:`\delta t` とすると、ブロックの時間幅 :math:`b\delta t` が相関時間より十分長いとき、ブロック間の相関は小さく、各ブロック平均の分散はほぼ :math:`1/b` に比例する。
ブロック数も :math:`M=n/b` に減るため、ブロックを長くしてもこの範囲では全体の標準誤差の推定値はほぼ一定になる。
一方、同じ測定区間でブロックを長くしすぎると、ブロックが数個しか残らず、標準誤差の推定値そのものが大きく揺らぐ。
負の相関も含めた\ :ref:`積分自己相関時間<integrated-autocorrelation-time>`\ は、瞬間値の分散と測定時間から平均の標準誤差を求めるのに使える。二つの平均の差には、その\ :ref:`共分散の寄与<error-propagation>`\ も入る。

.. _gas-pressure-example:

説明用の事例
------------

箱の粒子の質量を4倍にする
~~~~~~~~~~~~~~~~~~~~~~~~~~

一辺25 nmの箱に384個の点粒子を一様に置き、300 KのMaxwell分布から初速度を取る。
初速度に用いる正規乱数は共通とし、モル質量10と40 g/molを比較した。時間刻み2 psで2万ステップ（40 ns）進め、
各刻みで壁を越えた粒子を反射させて、6面に与えた力積を足した。その和を全面積と測定時間で割って圧力とした。
壁から求めた圧力はそれぞれ101.637、101.634 kPaで、式\ :eq:`gp-virial`\ に同じ初速度を入れた101.636 kPaに近い。
一方、式\ :eq:`gp-ideal`\ に設定温度を入れると101.792 kPaになる。各粒子の速さは反射の前後で等しいため、
この初速度の標本と熱平均の差は、測定時間を延ばしても残る。

.. figure:: images/gas_pressure_speeds.svg
   :name: fig-gp-speeds
   :width: 575px
   :align: center
   :alt: 質量40 g/molの速さ分布は10 g/molより低速に狭く集中し、山が約半分の速さにある。

   初速度のヒストグラムと、同じ質量・温度に対する式\ :eq:`gp-maxwell`\ の曲線。面積が1になるよう規格化した。

:numref:`fig-gp-speeds`\ で分布の山が低速側に移っても、壁に届く運動量流束はほぼ等しい。
壁との弾性反射だけでは速さは変化しない。図は与えた分布の形を示すもので、この模型で気体が熱平衡に近づいた証拠にはならない。

Arの対ポテンシャルの引力を打ち切る
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ArをLennard–Jones（LJ）粒子で表す。距離の尺度 :math:`\sigma=0.33952\ \mathrm{nm}` と
井戸の深さ :math:`\epsilon/k=116.79\ \mathrm K` はVrabecらのAr模型 [GasVrabec2001]_ に合わせた。

.. math::
   :label: gp-lj

   u(r)=4\epsilon\left[(\sigma/r)^{12}-(\sigma/r)^6\right] .

表では、全距離のLJと、:math:`r_c=2.5\sigma` 未満で :math:`u(r)-u(r_c)`、それ以遠で0とした模型を比べる。
両方とも式\ :eq:`gp-b2`\ を台形則で積分した。積分変数を :math:`x=r/(r+\sigma)` にすると無限遠は :math:`x=1` になり、
積分区間の分割数を4096から8192に増やしても、表の桁は変わらない。

.. list-table:: Ar模型の第二ビリアル係数（cm³/mol）
   :header-rows: 1
   :widths: 25 35 40

   * - 温度 (K)
     - 全距離のLJ
     - 打ち切り・シフトあり
   * - 200
     - −44.86
     - −29.81
   * - 273.15
     - −19.61
     - −8.75
   * - 400
     - 0.08
     - 7.42
   * - 500
     - 7.82
     - 13.66

引力が働く距離を狭めると、同じ温度でも :math:`B_2` は正の側に動く。全距離のLJでは約399 Kで符号が変わる。
273.15 Kではどちらの模型でも引力の寄与が勝つが、打ち切りとシフトによって負の係数の大きさは半分以下になる。
1 atmの理想モル体積約22.414 L/molを式\ :eq:`gp-z`\ に入れると、全距離のLJで :math:`Z-1\simeq-0.000875`、
打ち切ったLJで :math:`Z-1\simeq-0.000390` となる。同じ温度・モル体積での圧力低下はいずれも理想値の0.1 %未満である。これは密度の一次までの予測である。

相関のある測定値の誤差を読む
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

単位分散の時系列 :math:`X_i=0.9 X_{i-1}+\sqrt{1-0.9^2}\,\xi_i` を使い、圧力の揺らぎを模擬する。
:math:`X_0` と各 :math:`\xi_i` は独立な標準正規乱数とし、測定点を131072個とした。この模型では :math:`c_j=0.9^j` なので、
式\ :eq:`gp-sem`\ から全区間の平均の標準誤差0.0120が求まる。

.. figure:: images/gas_pressure_blocks.svg
   :name: fig-gp-blocks
   :width: 575px
   :align: center
   :alt: 標準誤差の推定値はブロック長1から増加し、数百点では理論値0.012付近にある。

   点は同じ時系列を異なる長さで区切った推定値、破線は自己相関から求めた理論値。横軸は対数目盛である。

:numref:`fig-gp-blocks`\ の左端で全点を独立とみなすと推定値は0.00277にすぎない。
256点ずつ平均すると0.0117となり、理論値に近づく。実際のMDでは相関時間は熱浴と系に依存する。
複数のブロック長で平坦な領域が得られず、長いブロックを十分に取れない場合は、測定時間が標準誤差の評価に足りない。

.. _gas-pressure-limits:

解釈と限界
----------

ここで用いたのは古典的な点粒子と剛体分子である。水素分子などで回転や振動の準位間隔が :math:`kT` と同程度以上なら、
内部自由度のエネルギーを古典的な等分配で見積もることには限界がある。

第二ビリアル係数から分かるのは低密度極限の傾きである。密度が高くなって三体以上の配置が効くと、二体だけでは圧力を予測できない。
また短距離の力場で打ち切り以遠の引力を近似的に戻すのが分散力の長距離補正である。補正の有無、ポテンシャルのシフト、
粒子数と全運動量の拘束により、小さな :math:`Z-1` の解釈は変わる。

液体や固体では運動と力の両方が圧力の揺らぎに寄与する。大きな\ :ref:`体積弾性率<bulk-modulus>`\ をもつ物質では、
平均体積のわずかな差が、大きな圧力差につながる。測定時間を延ばして圧力の統計誤差を小さくしても、力場や体積の選択による差は残る。

関連資料
--------

* :ref:`温度の計算<temperature>`、:ref:`平衡化と測定区間<equilibration>`、:ref:`状態方程式<equation-of-state>`
* `気体1 molはなぜ22.4 Lなのか？ <https://example.quloud-platform.quemix.com/gas_laws/argon_molar_volume.html>`__
* `気体の種類が違っても、1 molの体積はほぼ同じ？ <https://example.quloud-platform.quemix.com/gas_laws/five_gases_avogadro.html>`__

参考文献
--------

* M\. P. Allen and D. J. Tildesley, *Computer Simulation of Liquids*, 2nd ed. [RdfAllenTildesley2017]_.

.. [GasMaxwell1860] J. C. Maxwell, “Illustrations of the dynamical theory of gases. Part I,”
   *Philosophical Magazine* **19**, 19–32 (1860), `doi:10.1080/14786446008642818 <https://doi.org/10.1080/14786446008642818>`__.
.. [GasHarvey1998] S. C. Harvey, R. K.-Z. Tan and T. E. Cheatham III, “The flying ice cube: velocity rescaling in molecular dynamics leads to violation of energy equipartition,”
   *J. Comput. Chem.* **19**, 726–740 (1998), `doi:10.1002/(SICI)1096-987X(199805)19:7%3C726::AID-JCC4%3E3.0.CO;2-S <https://doi.org/10.1002/(SICI)1096-987X(199805)19:7%3C726::AID-JCC4%3E3.0.CO;2-S>`__.
.. [GasThompson2009] A. P. Thompson, S. J. Plimpton and W. Mattson, “General formulation of pressure and stress tensor for arbitrary many-body interaction potentials under periodic boundary conditions,”
   *J. Chem. Phys.* **131**, 154107 (2009), `doi:10.1063/1.3245303 <https://doi.org/10.1063/1.3245303>`__.
.. [GasVrabec2001] J. Vrabec, J. Stoll and H. Hasse, “A set of molecular models for symmetric quadrupolar fluids,”
   *J. Phys. Chem. B* **105**, 12126–12133 (2001), `doi:10.1021/jp012542o <https://doi.org/10.1021/jp012542o>`__.
