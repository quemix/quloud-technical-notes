.. _long-range-electrostatics:

長距離の静電相互作用：Ewald和とPME
====================================

周期境界条件の下では、一つのイオンが隣の箱だけでなく、その先の無数の周期像とも相互作用する。
Ewald和は、近い粒子対で計算する部分と、箱全体に広がる電荷密度から計算する部分にこの相互作用を分ける。
分け方を変えて計算時間を短くするとき、何を一定に保てばよいだろうか。

**前提知識**: :ref:`molecular-dynamics`、:ref:`md-force-evaluation`

**学習目標**:

* 中性の周期系でも、Coulomb和を定めるのに遠方の境界条件が要る理由を説明する。
* 遮蔽する電荷を足して引き、実空間・逆格子空間・自己項の式と、総和が分割に依存しない理由を導く。
* PMEのカットオフと格子間隔を同時に変える理由と、圧力に必要な精度を対照計算で判断する手順を説明する。

.. _conditional-convergence:

周期像をどの順に足すか
----------------------

一辺 :math:`L`、体積 :math:`V=L^3` の立方セルに、位置 :math:`\boldsymbol r_i`、電荷 :math:`q_i` の点粒子がある。
以下ではCoulomb定数を1とする。SIで距離をm、電荷をCで与える場合は、以下の静電エネルギーに
:math:`1/(4\pi\varepsilon_0)` を掛ける。GROMACSの単位（nm、電気素量、kJ/mol）では
:math:`f=1/(4\pi\varepsilon_0)=138.935\ldots\ {\rm kJ\,mol^{-1}\,nm}\,e^{-2}` に当たる。セル当たりの形式的な和は

.. math::
   :label: ew-periodic

   \begin{aligned}
   R_{ij\boldsymbol n}&=|\boldsymbol r_i-\boldsymbol r_j+L\boldsymbol n|,\\
   E&=\tfrac12\sum_{\boldsymbol n\in\mathbb Z^3}
       \sum_{ij}' q_iq_j/R_{ij\boldsymbol n}.
   \end{aligned}

プライムは :math:`\boldsymbol n=0,\ i=j` だけを除く。自分の周期像は別の位置にあるので和に入る。
係数 :math:`1/2` は同じ対を両向きから数えた分を戻す。

まずセルが中性でなければ、遠いセルも正味の電荷を持ち、そのままでは和が発散する。
中性でも個々の正負の項の絶対値を足した和は収束しない。遠くの中性なセル同士をまとめて扱うと、
セルが双極子を持つ場合には、相互作用が距離の逆3乗で減り、符号は向きに依存する。
半径 :math:`R`、厚さ :math:`dR` の殻に入るセルの数は :math:`R^2\,dR/V` に比例する。殻の寄与の絶対値を見積もると
:math:`R^2\,dR/R^3=dR/R` となり、どの向きまで含めて正負を相殺するかが効く。

これが **条件収束** の問題である。球や細長い試料など、広げていく領域の形と外側の媒質を定めて初めて、
巨視的な分極が作る場まで含めた値が定まる。同じ結晶でも、殻の途中でイオンを切り離す直接和は
大きく振動しうる。セルの双極子がゼロなら、後で求める双極子による表面項は消える。

.. _ewald-summation:

ガウス分布で分ける実空間和と逆格子和
------------------------------------

点電荷 :math:`q` に逆符号の球対称な電荷の雲を重ねると、遠方から見た正味電荷が消える。
元の電荷分布を保つため、遮蔽に使った雲と同じ形で符号が逆の雲を加え戻す [EwEwald]_。
幅を決める逆長さ :math:`\beta>0` と、積分が1になる形 :math:`g_\beta` を

.. math::
   :label: ew-gaussian

   g_\beta(\boldsymbol r)=(\beta/\sqrt\pi)^3 e^{-\beta^2 r^2},
   \qquad \widehat g_\beta(\boldsymbol k)=e^{-k^2/(4\beta^2)}

とする。半径 :math:`r` の内側にある雲は外からは点電荷に見え、外側にある薄い球殻は内側に一定の電位を作る。
無限遠を基準に単位電荷の雲の電位を足し合わせると

.. math::
   :label: ew-cloud-potential

   \phi_g(r)=\frac{4\pi}{r}\int_0^r s^2g_\beta(s)\,ds+
             4\pi\int_r^\infty s g_\beta(s)\,ds
            =\frac{\operatorname{erf}(\beta r)}r .

内側の積分を部分積分すると境界のガウス因子が外側の積分と相殺し、残った積分が誤差関数になる。
こうして雲は :math:`\operatorname{erf}(\beta r)/r` の電位を作る。
点電荷からこれを引いた電位と、足し戻した雲の電位の和は

.. math::
   :label: ew-split

   \frac1r=\frac{\operatorname{erfc}(\beta r)}r+
            \frac{\operatorname{erf}(\beta r)}r,\qquad
   \operatorname{erfc}(x)=1-\operatorname{erf}(x).

第1項は遠方で急減するので粒子対で直接足せる。第2項は原点でも滑らかである。
各粒子位置に置いた雲の周期的な密度をフーリエ級数にすると、波数
:math:`\boldsymbol k=2\pi\boldsymbol m/L` （:math:`\boldsymbol m` は整数3成分）での振幅は

.. math::
   :label: ew-density

   S(\boldsymbol k)=\sum_j q_j e^{-i\boldsymbol k\cdot\boldsymbol r_j},
   \qquad \rho_{\boldsymbol k}=V^{-1}S(\boldsymbol k)e^{-k^2/(4\beta^2)}

となる。Poisson方程式 :math:`\nabla^2\phi=-4\pi\rho` から、ゼロでない波数では
:math:`\phi_{\boldsymbol k}=4\pi\rho_{\boldsymbol k}/k^2` である。中性なら
:math:`S(0)=0` で、セル平均の電位はゼロに選べる。
一方、セルが双極子 :math:`\boldsymbol M=\sum_i q_i\boldsymbol r_i` を持つと :math:`S(\boldsymbol k)\simeq-i\boldsymbol k\cdot\boldsymbol M` で、
エネルギーの :math:`|S(\boldsymbol k)|^2/k^2` の極限は近づく向きによる。この長波長の境界寄与を省いた和が導体境界に対応する。

ゼロでない波数から作った電位を **元の点電荷の位置** で評価し、
:math:`\tfrac12\sum_i q_i\phi(\boldsymbol r_i)` を作ると、一方から :math:`S`、他方からその複素共役が現れる。

.. math::
   :label: ew-sums

   \begin{aligned}
   E_{\rm r}&=\tfrac12\sum_{\boldsymbol n,ij}'
      q_iq_j\,\operatorname{erfc}(\beta R_{ij\boldsymbol n})/R_{ij\boldsymbol n},\\
   E_{\rm k}&=\frac{2\pi}{V}\sum_{\boldsymbol k\ne0}
      \frac{e^{-k^2/(4\beta^2)}}{k^2}|S(\boldsymbol k)|^2 .
   \end{aligned}

.. _ewald-self-surface:

自分の雲の除去と試料表面の境界条件
----------------------------------

逆格子和には、粒子が自分の位置に置いた雲から受ける電位まで入っている。
式\ :eq:`ew-periodic`\ で省いた対に対応するので、極限
:math:`\lim_{r\to0}\operatorname{erf}(\beta r)/r=2\beta/\sqrt\pi` を使い、次の自己項を加える。

.. math::
   :label: ew-self

   E_{\rm self}=-\frac{\beta}{\sqrt\pi}\sum_i q_i^2 .

実空間で引いた雲と逆格子で戻す雲は同一である。実際、各自己対以外の核について
:math:`\partial_\beta[\operatorname{erfc}(\beta r)/r]=-2e^{-\beta^2r^2}/\sqrt\pi` は
:math:`\partial_\beta[\operatorname{erf}(\beta r)/r]` と打ち消し合う。
自己対では、雲の寄与のβ微分を式\ :eq:`ew-self`\ の自己項のβ微分が相殺する。中性セルで両方の和を収束させ、同じ境界条件を使えば、
:math:`\partial_\beta(E_{\rm r}+E_{\rm k}+E_{\rm self})=0` である。正味電荷 :math:`Q=\sum_i q_i` があると、
:math:`Q^2 e^{-k^2/(4\beta^2)}/k^2` の展開には発散項のほかに定数が残る。一様な中和背景で発散を相殺した和には、
この定数に由来する :math:`-\pi Q^2/(2\beta^2 V)` も必要である。

どれだけ細かく和を取っても、試料の外側は別に指定する必要がある。内部の比誘電率を1とし、球状に広げた
試料を比誘電率 :math:`\varepsilon_{\rm out}` の媒質で包む規約では、セルの双極子
:math:`\boldsymbol M=\sum_iq_i\boldsymbol r_i` に対して [EwSurface]_

.. math::
   :label: ew-boundary

   E_{\rm surf}=\frac{2\pi|\boldsymbol M|^2}{(2\varepsilon_{\rm out}+1)V},
   \qquad E=E_{\rm r}+E_{\rm k}+E_{\rm self}+E_{\rm surf} .

完全導体で包む極限（tin-foil境界条件）では表面項はゼロ、真空なら分母の括弧は3である。
GROMACS 2026.2では ``epsilon-surface`` の既定値0で表面補正を無効にするので、通常の三次元周期系では導体境界に対応する。
有限の外部誘電率を指定するには、どの周期像の座標から :math:`\boldsymbol M` を作るかも決める必要がある。
移動する電荷を箱に折り返すと :math:`\boldsymbol M` が不連続に変わるため、同版のマニュアルは自由に移動する電荷がある系にこの補正を使わないよう注意している。
帯電系の\ :ref:`一様な背景電荷<charged-defects>`\ とスラブの双極子補正には、それぞれの境界条件が要る。

.. _ewald-errors:

二つの打ち切りで残る誤差
------------------------

実空間の半径 :math:`r_{\rm c}` では、短距離電位が裸の :math:`1/r` に対してどれだけ残るかを測れる。
逆格子の打ち切り波数 :math:`k_{\max}` では、雲のフーリエ係数がどこまで減衰したかを測れる。

.. math::
   :label: ew-tails

   \eta_{\rm r}=\operatorname{erfc}(\beta r_{\rm c}),\qquad
   \eta_{\rm k}=\exp[-k_{\max}^2/(4\beta^2)] .

GROMACSは :math:`\operatorname{erfc}(\beta r_{\rm c})=` ``ewald-rtol`` となるように :math:`\beta` を決める。
この値は短距離電位 :math:`\operatorname{erfc}(\beta r_{\rm c})/r_{\rm c}` と裸の :math:`1/r_{\rm c}` の比そのものである。
したがって計算事例のように ``ewald-rtol`` を固定し ``rcoulomb`` を5倍にすると、:math:`\beta` は自動的に1/5になる。
この比だけから力や圧力の相対誤差は求まらない。

同じ :math:`r_{\rm c}` で :math:`\beta` を大きくすると実空間和は早く減衰するが、
逆格子和には高波数まで残る。二つを別々に打ち切って、どちらが精度を制限しているかを調べられる。

.. _particle-mesh-ewald:

電荷を格子に配るPME
-------------------

逆格子ベクトルごとに全粒子について :math:`S(\boldsymbol k)` を作る通常のEwald和では、
粒子密度と精度を固定し、実空間と逆格子の費用を釣り合わせる :math:`\beta` を選んでも、費用は :math:`O(N^{3/2})` となる（:math:`N` は粒子数）。
逆格子側に格子を使う方法にHockneyとEastwoodのP3Mがある。
粒子メッシュEwald法（PME） [EwDarden]_ は、等間隔格子に電荷を配り、一度の高速フーリエ変換（FFT）で
格子上の全波数の振幅を得る。滑らかなPME（SPME） [EwEssmann]_ では次の順に計算する。

#. 位置を格子間隔 :math:`h` で割り、各方向で近くの :math:`p` 点にBスプラインの重みを掛けて電荷を分配する。
   一次元の重みの和は1なので、三方向の重みの積で配っても電荷を保存する。
#. 格子電荷をFFTし、電荷を広げたスプラインの応答を補正して、式\ :eq:`ew-sums`\ の逆格子の核を掛ける。
   逆FFTで、格子上の全電荷（周期像を含む）が各格子点に作る電位が得られる。
#. 粒子を動かすと周囲の格子点への重みが変わる。格子の電位と重みの位置微分から、粒子位置に働く
   力を補間する。実空間の短距離力は従来どおり粒子対から求める。

格子点の総数を :math:`M_{\rm grid}` とするとFFTの費用は :math:`O(M_{\rm grid}\log M_{\rm grid})`、
電荷分配の費用は :math:`O(Np^3)` である。粒子密度と格子間隔、次数を保つと格子点数は粒子数に比例し、
全体の費用は :math:`O(N\log N)` になる。

.. _pme-parameters:

カットオフと格子間隔を一緒に変える理由
--------------------------------------

GROMACSの ``fourierspacing`` は格子間隔の上限を指定する。格子点数を自動で選ぶと、FFTに適した候補へ切り上げるため、実際の間隔は指定より小さくなることがある。
2026.2のマニュアルの ``fourier-nx`` の説明では2・3・5・7の小さい素因数からなる格子点数を推奨する。
``pme-order`` は各軸で電荷を配る点の数で、4なら3次多項式のスプラインである。
格子を細かくするほど、あるいは近くの多くの点を使って補間するほど、粒子位置の情報を細かく表せる。

許容する :math:`\eta_{\rm r}` を固定して :math:`r_{\rm c}` を :math:`s` 倍にすると、
式\ :eq:`ew-tails`\ から :math:`\beta` は :math:`1/s` 倍になる。格子が区別できる一方向の
最高波数は約 :math:`\pi/h` で、これを式\ :eq:`ew-tails`\ に入れると、逆格子のガウス因子の目安は

.. math::

   \eta_{\rm k}^{\rm PME}\simeq\exp[-\pi^2/(4\beta^2 h^2)]

となる。この減衰も保つためには :math:`\beta h` を一定にすればよい。必要な格子間隔は

.. math::
   :label: ew-scale

   \begin{aligned}
   r_{\rm c}'=s r_{\rm c},\quad \beta' r_{\rm c}'=\beta r_{\rm c}
       &\quad\Longrightarrow\quad \beta'=\beta/s,\\
   \beta'h'=\beta h &\quad\Longrightarrow\quad h'=s h .
   \end{aligned}

のように元の :math:`s` 倍になる。こうすれば、erfcの減衰を決める :math:`\beta r_{\rm c}` と、
雲の幅に入る格子点数の目安 :math:`1/(\beta h)` を保てる。GROMACSの ``mdrun -tunepme`` も、
実空間と格子の負荷を調整する際に ``rcoulomb`` と ``fourierspacing`` を同じ倍率で変える。この調整で保つのは、実空間と逆空間で打ち切りを決める減衰の目安である。
実際のエネルギーや力の誤差には、各波数の :math:`|S|^2` や、格子に対する粒子の位置に依存する補間誤差も効くため、同じになるとは限らない。
希薄な気体では箱の空いた部分にもFFT格子が必要になる。カットオフを延ばして粒子対を多く調べる費用を払っても、
粗い格子に変えることで計算が速くなる場合がある。

.. _electrostatics-pressure:

静電相互作用が圧力に与える寄与
------------------------------

分率座標を固定して箱を等方的に広げると、粒子間距離だけでなく逆格子の波数と :math:`1/V` も変わる。
静電エネルギーから得る\ :ref:`ビリアル圧力<virial-pressure>`\ への寄与は
:math:`P_{\rm el}=-(\partial E/\partial V)_{\{\boldsymbol r_i/L\}}` である。
:math:`\beta` を固定すれば自己項の体積微分はゼロだが、逆格子項の微分は一般にゼロでない。
実空間と逆格子空間への配分は分割や電位の基準に依存するので、同じ規約で全項を合わせた圧力を比べる。

力場で特定の分子内の対を除外する場合、短距離の粒子対を省いても逆格子和にはその対が含まれる。
除外する対を一度ずつ数え、分子内距離を :math:`r_{ij}` とすると、差し引くために加える項は

.. math::

   E_{\rm excl}=-\sum_{(i,j)\in{\rm excl}}q_iq_j\,\operatorname{erf}(\beta r_{ij})/r_{ij}

となる。事例のCO₂にはこの分子内除外がある。GROMACSのエネルギー出力ではこの補正を ``Coulomb (SR)`` に含める。
Lennard-Jones相互作用に対する分散補正（``DispCorr``）は別のエネルギー・圧力の寄与である。

.. _electrostatics-example:

説明用の事例：岩塩の直接和と中性の箱
------------------------------------

最近接距離と電荷の絶対値を1とする岩塩格子を考える。整数格子点 :math:`(a,b,c)` に
:math:`(-1)^{a+b+c}` の電荷を置き、原点の正イオンでの電位の符号を反転した値をマーデルング定数とする。
直接和では原点を除き、半径 :math:`R` の球、または各軸で :math:`-R,\ldots,R-1` を含む中性の立方体を使った。

.. list-table:: 原点の電位から求めたマーデルング定数
   :header-rows: 1

   * - :math:`R`
     - 球内の全イオン
     - 中性の立方体
   * - 4
     - −4.508685
     - 1.747721
   * - 8
     - 0.102809
     - 1.747574
   * - 16
     - −4.601541
     - 1.747565
   * - 32
     - −0.554069
     - 1.747565

球面が切る最外殻の符号で直接和は大きく振れる。一方、Ewald和では :math:`L=2` の8イオンセルで
原点の電位とセルエネルギーの関係 :math:`\alpha_{\rm M}=-2E/8` を使える。
導体境界で実空間半径9、各軸 :math:`|m_\alpha|\le9` とすると、:math:`\beta=0.8,1.4,2.0` の
いずれも1.747564595となり、Kittelの文献値1.747565と丸めた桁まで一致する。
この8イオンセルは中性で双極子もゼロなので、完全なセルを球状に並べた極限も同じ値になる [EwSurface]_。
表の球はイオン単位で切っているため、帯電した最外殻が直接和を大きく振動させる。

次に :math:`L=8` の箱で正負各16個の単位電荷を一様乱数で配置し、同じ一配置で誤差を調べた。
ここでも長さ・電荷・エネルギーは模型単位である。半径10、各軸の殻番号18まで足した基準値は
:math:`E=-9.7109460374`。殻番号は含める整数ベクトルの :math:`\max_\alpha|m_\alpha|` の上限である。
:numref:`ew-cutoffs-fig`\ の左で半径3を見ると、:math:`\beta` を0.8から1.2に上げて誤差は
:math:`7.39\times10^{-5}` から :math:`7.22\times10^{-8}` に減る。同じ変更で右の殻番号4の誤差は0.00421から0.301に増える。

.. _ew-cutoffs-fig:

.. figure:: images/ewald_cutoffs.svg
   :width: 680px
   :alt: 分割パラメータを大きくすると、同じ半径での誤差は小さくなり、同じ逆格子の殻番号での誤差は大きくなる。

   中性の32電荷セルのエネルギーと基準値の差の絶対値。左は逆格子の殻番号を18、右は実空間半径を10に固定した。
   丸の実線は :math:`\beta=0.8`、四角の破線は :math:`\beta=1.2`。倍精度の丸めに近い絶対誤差 :math:`10^{-14}` 未満の点は省いた。

同じ配置で、逆格子和をFFTとスプラインに置き換えた。:math:`r_{\rm c}=2,\ \beta=1.5` で格子間隔を
0.5から0.25に縮めると、基準値からの絶対誤差は2点の線形補間で 3.63 から 1.16、4点の3次補間で
0.333 から 0.0142 に減る。後者の細かい格子を出発点として、半径と間隔をともに2倍にし、
:math:`\beta=0.75` とすると誤差は 0.00541 となる。全エネルギーの基準値の絶対値で割ると、同時変更の前後で0.146 %と0.0557 %である。

差の大部分は逆格子項から来る。半径2と4で残した実空間の打ち切り誤差は :math:`6.45\times10^{-6}` と
:math:`6.55\times10^{-6}` でほぼ等しい。一方、:math:`\beta` を半分にすると自己項の絶対値は半減し、
この配置の :math:`E_{\rm k}` も17.72から6.05へ減る。格子近似の誤差を各 :math:`E_{\rm k}` で割ると
:math:`8.00\times10^{-4}` と :math:`8.96\times10^{-4}` で近い。誤差の割合が近くても、近似する項の大きさが変われば絶対誤差は変わる。

この模型の :math:`\beta r_{\rm c}=3,\ \beta h=0.375` は、GROMACS 2026.2で :math:`r_{\rm c}=1` nm、
``ewald-rtol`` と ``fourierspacing`` を既定の :math:`10^{-5}` と0.12 nmにした場合に近い
（:math:`\beta\simeq3.12` nm⁻¹、指定間隔で :math:`\beta h\simeq0.375` ）。
同版のマニュアルでは0.12 nmと4次補間の静電エネルギーの精度を約 :math:`5\times10^{-3}` と見積もっている。

.. _electrostatics-limits:

解釈と限界
----------

すべての原子の電荷がゼロなら静電エネルギーも力もゼロで、PMEと打ち切り法との差は生じない。
分子全体の電荷がゼロでも、CO₂のように原子に部分電荷を置くと四重極による分子間相互作用が残る。
単純な打ち切り、反応場法、導体境界のPMEでは、遠方の扱いが異なる。

一配置のエネルギー誤差だけでは、圧力への影響は定まらない。静電圧力の寄与だけなら、同じ軌跡の各配置で、
分率座標を保って体積を :math:`V\pm\delta V` に変え、各設定の静電エネルギーを再評価できる。
設定ごとに分割パラメータ・格子点数・カットオフを固定し、微小な体積変更で対がカットオフをまたがない範囲なら、
大きい体積のエネルギーから小さい体積の値を引き、:math:`-2\delta V` で割ると静電圧力を近似できる。
同一配置での二設定の差を取ってから平均し、\ :ref:`ブロック平均<block-average>`\ で標準誤差を求めれば、配置ごとに共通する揺らぎを差し引ける。

GROMACSの ``gmx mdrun -rerun`` はこうした配置ごとのポテンシャルや力の再評価に使えるが、
拘束を更新せず、ビリアルや圧力を出力しない。拘束を含む全圧力には、事例のように共通の初期状態から
二つの設定で短いMDを走らせ、独立な出発状態ごとに対応する圧力差を取る方法がある。
設定によって平衡で訪れる配置の分布まで変わるかは、それぞれの設定で得た長時間平均とその統計誤差から別に評価する。

関連資料
--------

* :ref:`gas-pressure`、:ref:`charged-defects`
* 計算事例：`CO₂の静電カットオフとPME格子を変えた対照計算 <https://example.quloud-platform.quemix.com/gas_laws/reproduction.html#gas-reproduction-pme>`__

参考文献
--------

* C\. Kittel, *Introduction to Solid State Physics*, 8th ed., Ch. 3, “Crystal Binding and Elastic Constants,” 節 “Ionic Crystals” (Wiley, 2005). 岩塩のマーデルング定数と最近接距離による規格化。
* [RdfAllenTildesley2017]_ の周期境界条件と長距離力の解説。
* GROMACS 2026.2, `Long Range Electrostatics <https://manual.gromacs.org/2026.2/reference-manual/functions/long-range-electrostatics.html>`__、
  `MDP options: Ewald <https://manual.gromacs.org/2026.2/user-guide/mdp-options.html#ewald>`__、
  `PME tuning <https://manual.gromacs.org/2026.2/user-guide/mdrun-performance.html>`__、
  `Rerunning a simulation <https://manual.gromacs.org/2026.2/user-guide/mdrun-features.html>`__。

.. [EwEwald] P\. P. Ewald, “Die Berechnung optischer und elektrostatischer Gitterpotentiale,” *Ann. Phys.* **369**, 253–287 (1921). https://doi.org/10.1002/andp.19213690304
.. [EwSurface] S\. W. de Leeuw, J. W. Perram and E. R. Smith, “Simulation of electrostatic systems in periodic boundary conditions. I. Lattice sums and dielectric constants,” *Proc. R. Soc. Lond. A* **373**, 27–56 (1980). https://doi.org/10.1098/rspa.1980.0135
.. [EwDarden] T\. Darden, D. York and L. Pedersen, “Particle mesh Ewald: An N·log(N) method for Ewald sums in large systems,” *J. Chem. Phys.* **98**, 10089–10092 (1993). https://doi.org/10.1063/1.464397
.. [EwEssmann] U\. Essmann, L. Perera, M. L. Berkowitz, T. Darden, H. Lee and L. G. Pedersen, “A smooth particle mesh Ewald method,” *J. Chem. Phys.* **103**, 8577–8593 (1995). https://doi.org/10.1063/1.470117
