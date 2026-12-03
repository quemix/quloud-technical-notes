.. _stochastic-thermostats:

確率的な熱浴：Langevin動力学と速度の再スケーリング
======================================================

気体の全運動エネルギーから求めた温度が浴温と一致していても、分子の重心が速く飛び過ぎ、回転が遅過ぎることがある。
確率的な熱浴には、各原子の速度に摩擦と独立な乱数を加える方法と、全速度に共通の倍率を掛ける方法がある。
両者が何を正準分布に従わせるかを区別すると、部分系の温度と、熱浴を付けた軌跡から求めた拡散係数の読み方が分かる。

**前提知識**: :ref:`熱浴と圧力浴<thermostat-barostat>`、:ref:`運動エネルギーと温度<temperature>`、:ref:`気体の圧力と分子の運動<gas-pressure>`。

**学習目標**:

* 摩擦と乱数の力から、速度分布が浴温に対応する分散に緩和する過程を導く。
* 全速度に同じ倍率を掛けたとき、全体と部分系の運動エネルギーのどちらが熱化するかを説明する。
* 速度相関と拡散係数への摩擦の影響を見積もり、独立な軌跡から平均の統計誤差を求める。

.. _langevin-dynamics:

速度に比例する摩擦とランダムな力
----------------------------------

質量 :math:`m_i` の原子 :math:`i` の座標と速度を :math:`\boldsymbol r_i,\boldsymbol v_i` とする。
Langevin動力学では、ポテンシャル :math:`U` からの力 :math:`\boldsymbol F_i=-\nabla_i U` に二つの力を加える。
一つは浴に対する速度に逆らう摩擦、もう一つは熱運動を励起するランダムな力である。静止した浴での運動方程式は

.. math::
   :label: st-langevin

   m_i\dot{\boldsymbol v}_i
     =\boldsymbol F_i-m_i\gamma_i\boldsymbol v_i+\boldsymbol R_i(t),\qquad
   \dot{\boldsymbol r}_i=\boldsymbol v_i .

:math:`\gamma_i` は逆時間の次元をもつ摩擦係数である。外力のない粒子で、乱数について平均すると、
条件付き平均速度は初速度の :math:`e^{-\gamma_i t}` 倍になる。この平均が :math:`1/e` に減る時間が :math:`\tau=1/\gamma_i` である。
摩擦だけを作用させると運動は止まる。温度 :math:`T` の浴を表すには、摩擦によるエネルギーの損失を、
速度に依存しない乱数の力による供給で補う必要がある。

.. _fluctuation-dissipation:

揺動散逸の関係と速度の分散
----------------------------

一定温度の浴が独立な直交座標に作用する場合、平均ゼロのガウス白色雑音 :math:`R_{i\alpha}` を使う。
原子番号 :math:`i,j`、直交成分 :math:`\alpha,\beta` の間の相関は、ボルツマン定数 :math:`k_{\rm B}` を用いて

.. math::
   :label: st-noise

   \langle R_{i\alpha}(t)R_{j\beta}(t')\rangle
    =2m_i\gamma_i k_{\rm B}T\,
      \delta_{ij}\delta_{\alpha\beta}\delta(t-t') .

時間についてのデルタ関数は、重ならない時間区間で力積が独立であることを表す。
雑音の強さが摩擦と温度の積に比例し、比例係数が :math:`2m_i k_{\rm B}` に決まるのが揺動散逸の関係である。摩擦を強くして同じ温度を保つには、雑音の力積の分散も大きくする。

この係数を自由粒子の1成分で求めよう。添字を省き、標準Wiener過程 :math:`W` の独立な増分 :math:`dW` の平均を0、
分散を :math:`dt` とする。速度の確率微分方程式で雑音の振幅を未定の :math:`b` と置き、積分因子を掛けると

.. math::
   :label: st-ou-solution

   \begin{aligned}
   dv&=-\gamma v\,dt+b\,dW,\\
   v(t)&=e^{-\gamma t}v(0)
         +b\int_0^t e^{-\gamma(t-s)}\,dW(s).
   \end{aligned}

右辺の積分の平均はゼロ、分散は重みの二乗の積分である。初速度が以後の雑音と独立なら

.. math::
   :label: st-ou-variance

   \begin{aligned}
   {\rm Var}\,v(t)&=e^{-2\gamma t}{\rm Var}\,v(0)
                     +\frac{b^2}{2\gamma}(1-e^{-2\gamma t}),\\
   b^2&=2\gamma k_{\rm B}T/m .
   \end{aligned}

2行目は、長時間での分散を\ :ref:`Maxwell分布<maxwell-boltzmann-distribution>`\ の :math:`k_{\rm B}T/m` と一致させた結果である。
これを力の単位に戻せば\ :eq:`st-noise`\ になる。速度の平均は時定数 :math:`1/\gamma` で、
平均二乗速度の平衡値からのずれは時定数 :math:`1/(2\gamma)` で減衰する。

.. _langevin-integration:

時間刻み1回で速度にどれだけ乱数を加えるか
--------------------------------------------

自由粒子の速度はOrnstein–Uhlenbeck過程である。\ :eq:`st-ou-solution`\ を時間刻み :math:`\Delta t` に適用すると、
雑音の積分を標準正規乱数 :math:`\xi` 一つで表せる。減衰率 :math:`a` と更新は

.. math::
   :label: st-ou-step

   a=e^{-\gamma\Delta t},\qquad
   v'=a v+\sqrt{(1-a^2)k_{\rm B}T/m}\,\xi .

古い速度が平衡分散を持てば、新しい分散は :math:`[a^2+(1-a^2)]k_{\rm B}T/m` で元に戻る。
乱数は各ステップ、各独立成分で引き直す。この更新が厳密なのは摩擦と雑音の部分である。
力のある系では、力による速度更新、速度による位置更新、この熱浴更新を組み合わせる。
保存力による連続時間の運動は正準分布を保ち、熱浴の更新も位置を固定したままMaxwell分布を保つ。
そのため両者を合わせた連続時間のLangevin方程式は正準分布を不変にする。離散時間では分割による誤差が残る。

BAOABは、力による速度更新（B）と位置更新（A）を半刻みずつ、熱浴更新（O）の前後に対称に配置する分割法である [MdLeimkuhler2013]_。
GROMACS 2026.2の確率的動力学（``integrator=sd``）は、力で進めた速度に摩擦・雑音の力積を加える方法を使う [StGoga2012]_。
速度の変化は\ :eq:`st-ou-step`\ と同じ係数をもち、位置はその変化の半分を加えた速度で進める。
この設定の ``tau-t`` は :math:`1/\gamma` に相当する。異なる熱浴を同じ数値の時定数で比べるときは、
その時間で緩和する量が平均速度かエネルギーかを区別する（次の節の :math:`\tau_K` との対応を参照）。

.. _stochastic-velocity-rescaling:

全運動エネルギーを揺らがせる速度スケーリング
----------------------------------------------

Bussiらの確率的速度スケーリング（V-rescale）は、同じ浴に結合した速度の組に共通の倍率を掛ける [MdBussi2007]_。
正準分布で独立な二次の運動自由度を :math:`f` とし、その運動エネルギーの和を :math:`K`、平均を :math:`\bar K` とする。
各成分がガウス分布に従うので :math:`2K/(k_{\rm B}T)` は自由度 :math:`f` のカイ二乗分布に従う。したがって

.. math::
   :label: st-canonical-k

   P(K)\propto K^{f/2-1}e^{-K/(k_{\rm B}T)},\quad
   \bar K=\tfrac f2 k_{\rm B}T,\quad
   {\rm Var}\,K=\tfrac f2(k_{\rm B}T)^2 .

速度スケーリングで目標にするのは、この幅を持つ分布である。
熱浴だけの更新を、平均エネルギーの緩和時間 :math:`\tau_K` を使う伊藤の確率微分方程式で書くと

.. math::
   :label: st-bussi-k

   dK=\frac{\bar K-K}{\tau_K}\,dt
       +2\sqrt{\frac{K\bar K}{f\tau_K}}\,dW .

第1項は平均を :math:`\bar K` へ戻す。第2項の強さで平衡分布の幅が決まる。
GROMACS 2026.2のV-rescaleでは ``tau-t`` がこの :math:`\tau_K` である。同じ値の ``tau-t`` をSDに与えると、
:eq:`st-ou-variance`\ により運動エネルギーのずれは :math:`1/(2\gamma)`、つまり ``tau-t`` の半分の時間で戻る。
この方程式の平衡分布が\ :eq:`st-canonical-k`\ になることを確かめるため、:math:`dt` と :math:`dW` の係数をそれぞれ :math:`A(K),B(K)` とし、
エネルギー軸上の定常確率流をゼロと置く。:math:`K>0` で

.. math::
   :label: st-k-stationary

   \begin{aligned}
   A P&=\tfrac12\partial_K(B^2P),\\
   \partial_K\ln P&=\frac{2A}{B^2}-\partial_K\ln B^2
        =\frac{f/2-1}{K}-\frac{1}{k_{\rm B}T}.
   \end{aligned}

積分すれば\ :eq:`st-canonical-k`\ に戻る。新しい値 :math:`K'` を実現する共通の倍率 :math:`\alpha` は :math:`\alpha^2=K'/K` を満たす。
:ref:`Berendsen法<thermostat-barostat>`\ にはこの揺らぎを与える確率項がなく、正準分布のエネルギー分散を再現しない。

.. _global-vs-local-thermostat:

全体が適温でも部分系の温度が異なる理由
----------------------------------------

相互作用しない二つの自由粒子群A、Bを、まとめて一つの速度スケーリング浴につなぐ。
部分系の自由度 :math:`f_j` と運動エネルギー :math:`K_j` から\ :eq:`md-kinetic-temperature`\ に従って瞬間温度
:math:`T_j=2K_j/(f_j k_{\rm B})` を求める。スケーリングの前後には

.. math::
   :label: st-ratio

   K_j'=\alpha^2 K_j,\qquad
   \frac{T_{\rm A}'}{T_{\rm B}'}=\frac{T_{\rm A}}{T_{\rm B}} .

それぞれの速度は次の浴更新まで一定なので、初めにこの比が9なら、全体の :math:`K` がどう揺らいでも比は9のままである。
速度スケーリング浴が正準分布に従わせるのは全体の :math:`K` だけで、それを各部分系にどう分けるかは系自身のエネルギー交換が決める。
実在の気体では衝突により分配が変わるが、衝突がまれな場合は\ :ref:`並進と回転の熱平衡<translational-rotational-equilibration>`\ に時間がかかる。

各速度成分に独立なLangevinの浴を付けると、1成分ごとに\ :eq:`st-ou-variance`\ の緩和が働く。
互いに衝突しない粒子でも、独立な乱数がそれぞれの速度を直接熱化する。
また、全粒子が同じ摩擦係数をもつとき、全運動量の方程式には摩擦に加えて原子ごとの雑音の和が残る。
重心を自由にした系では、その速度も総質量に応じて揺らぐ。
重心を固定する場合や結合を拘束する場合は、許された速度の成分に浴を作用させ、
温度の分母に使う\ :ref:`自由度<constraint-degrees-of-freedom>`\ も合わせる。
GROMACSのように一定間隔で重心速度を除く場合は、除去の間に乱数が重心速度を再び作るため、重心の3自由度を引いた温度はわずかに高く出る。

.. _thermostat-dynamics:

速度の記憶、平均二乗変位、拡散係数
------------------------------------

平衡分布が同じでも、運動をどのくらい長く記憶するかは熱浴で変わる。
自由粒子1個の1成分を平衡速度分布から出発させると、初速度と後の雑音の相関はゼロなので、
\ :eq:`st-ou-solution`\ から速度の自己相関 :math:`C_v` を得る。

.. math::
   :label: st-vacf

   C_v(t)=\langle v(t)v(0)\rangle=(k_{\rm B}T/m)e^{-\gamma t}
   \qquad(t\ge0).

変位は速度の時間積分である。その二乗の平均を取ると、二時刻の速度相関を積分することになる。
平衡では相関は時間差 :math:`s` だけの関数で、時間差が同じ組をまとめると\ :ref:`平均二乗変位<mean-squared-displacement>`\ は

.. math::
   :label: st-msd

   \begin{aligned}
   \langle[x(t)-x(0)]^2\rangle
      &=2\int_0^t(t-s)C_v(s)\,ds\\
      &=\frac{2k_{\rm B}T}{m\gamma}
         \left[t-\frac{1-e^{-\gamma t}}{\gamma}\right].
   \end{aligned}

:math:`t\ll1/\gamma` では括弧内の一次の項が消え、平均二乗変位は :math:`(k_{\rm B}T/m)t^2` になる。
粒子が初速度で飛び続ける弾道運動である。:math:`t\gg1/\gamma` では直線に近づき、
一次元の\ :ref:`Einsteinの関係<einstein-relation>`\ により、その傾きの半分が拡散係数となる。

.. math::
   :label: st-diffusion

   D=\lim_{t\to\infty}\frac{\langle[x(t)-x(0)]^2\rangle}{2t}
     =\frac{k_{\rm B}T}{m\gamma} .

この自由粒子では浴の摩擦を強めるほど拡散は遅くなる。摩擦をゼロにした自由粒子は弾道運動を続け、有限の拡散係数を持たない。
分子間衝突のある流体には熱浴を外しても速度を変える機構があり、上式をそのまま流体の輸送係数には使えない。
TIP3P水の計算では、Langevin熱浴やAndersen熱浴を強く結合すると、熱浴を使わないNVE計算に比べて自己拡散係数が下がり、せん断粘度は上がった [StBasconi]_。

振動にも摩擦の時間尺度が現れる。弱く減衰する調和振動子では、平均変位の方程式に :math:`\gamma\dot x` が加わり、
振動振幅の包絡線は :math:`e^{-\gamma t/2}` で減衰する。相関が早く失われると、
そのフーリエ変換である\ :ref:`パワースペクトル<power-spectrum>`\ の線が広がる。
平衡構造を採取するために選んだ浴が、分子の衝突時間や振動線幅を測る軌跡にも適するかは別途判断する必要がある。

.. _random-seeds:

乱数のシードと独立な軌跡の標準誤差
------------------------------------

乱数のシードは初期速度と浴の乱数列を再現するための情報である。
GROMACS 2026.2では、初速度の生成に使う ``gen-seed`` と、SD・BDの熱雑音やV-rescaleの乱数に使う ``ld-seed`` を区別する。
どちらも既定値 -1 では ``gmx grompp`` が擬似乱数でシードを選び、選んだ値を出力に表示する。
同じシードでも、並列度や演算精度によって力を足す順序や丸め誤差が変わり、\ :ref:`個々の軌跡が一致しない<trajectory-reproducibility>`\ 場合がある。

平均の不確かさを調べるには、初期速度と熱浴の乱数列を独立に変え、同じ条件で :math:`J` 本の軌跡を用意する。
各軌跡について\ :ref:`平衡化<equilibration>`\ 後の同じ長さの区間から観測量を一つずつ推定し、その値を :math:`Y_j` とする。
独立な推定値の平均とその標準誤差は

.. math::
   :label: st-standard-error

   \bar Y=\frac1J\sum_{j=1}^J Y_j,\qquad
   {\rm SE}(\bar Y)=\sqrt{\frac{\sum_j(Y_j-\bar Y)^2}{J(J-1)}} .

同じ井戸に閉じ込められた短い軌跡をシードだけ変えても、訪れていない配置から来る偏りは見えない。
初期構造に複数の長寿命状態があるときは、そこからの緩和も考える。1本の長い軌跡では、
相関時間より長い区間ごとに\ :ref:`ブロック平均<block-average>`\ を求め、区間を長くしたときに誤差の推定が安定するかを見る。
隣り合ったフレームを全部独立とみなすと、正の相関が残る観測量の標準誤差を小さく見積もる。
軌跡の数が少ないと、\ :ref:`独立な軌跡から求める信頼区間<replica-errors>`\ は1標準誤差に比べて広くなる。

.. _stochastic-example:

説明用の事例：二つの粒子群の温度と自由粒子の拡散
--------------------------------------------------

A、Bそれぞれ32個の独立な一次元速度をもつ自由粒子群を作る。以下は :math:`k_{\rm B}=T=m=1` の模型単位である。
各群の初速度を正規乱数から生成し、瞬間温度がAで1.8、Bで0.2になるよう群ごとに規格化する。
全体の温度は初めから1である。速度スケーリングは全64自由度を一つの組として :math:`\tau_K=1`、
局所Langevinは :math:`\gamma=0.5` とする。これで全体浴の :math:`\tau_K` と局所浴の :math:`1/(2\gamma)` がどちらも1になり、
平均運動エネルギーが戻る時間をそろえて分配の違いを比較できる。

局所浴は\ :eq:`st-ou-step`\ で進める。全体浴では、エネルギーを正に保つ\ :eq:`st-bussi-k`\ の有限時間更新を使う。
その形は、質量重み付き速度ベクトルの長さ :math:`\sqrt{2K}` を用いると分かる。このベクトルの初期方向を第1軸に取り、
その方向に正規乱数 :math:`\xi`、直交する :math:`f-1` 成分に独立な正規乱数を用意する。後者の二乗和を :math:`S` とすると

.. math::
   :label: st-radial-step

   \begin{aligned}
   c&=e^{-\Delta t/\tau_K},\qquad q=(1-c)k_{\rm B}T,\\
   2K'&=\big(\sqrt{2cK}+\sqrt q\,\xi\big)^2+q S,\qquad
   S\sim\chi^2_{f-1}.
   \end{aligned}

これは\ :eq:`st-bussi-k`\ の有限時間の解で、Bussiらの付録の解と同じである [MdBussi2007]_。
倍率 :math:`\alpha` の大きさは :math:`\sqrt{K'/K}` で、符号は :math:`\sqrt{2cK}+\sqrt q\,\xi` の符号に取る。
このガウスベクトルは新しい長さを引くための補助変数である。実際の速度には、そこから求めた共通の倍率だけを掛ける。
なぜこの引き方でよいのかは、各補助成分 :math:`w_i` を緩和率 :math:`1/(2\tau_K)` のOrnstein–Uhlenbeck過程と考えると分かる。
:math:`K=\sum_i w_i^2/2` の微小変化では、:math:`\sum_i w_i\,dw_i` に加え、雑音の二乗から
:math:`\sum_i(dw_i)^2/2=f k_{\rm B}T\,dt/(2\tau_K)` が生じる。ドリフトは :math:`(\bar K-K)dt/\tau_K`、
雑音部分の分散は :math:`(2K k_{\rm B}T/\tau_K)dt` となり、どちらも\ :eq:`st-bussi-k`\ に一致する。
\ :numref:`st-groups-fig`\ の左では、刻み0.05で128本を進めた。時刻5から10までの平均を取ると、全体浴でのAとBの温度は1.813と0.201、局所浴では0.987と0.985になった。
全体浴の温度比は各軌跡の各時刻でも厳密に9である。局所浴ではそれぞれの群が同じ温度に近づく。

拡散の計算では、温度差を付けず、初めから平衡速度分布に従う一次元粒子1024個を各軌跡に用いた。
各粒子の速度を\ :eq:`st-ou-step`\ で更新し、刻み :math:`0.05/\gamma` の台形則で変位を積算する。
時刻 :math:`10/\gamma` と :math:`20/\gamma` の平均二乗変位の差を時刻の差で割り、その半分を :math:`D` の推定値とした。
摩擦 :math:`\gamma=0.5,\,1,\,2` の順に :math:`D=1.958\pm0.032,\ 0.988\pm0.017,\ 0.512\pm0.007` を得る。
各値の誤差は、粒子平均の傾きの半分から得た16個の拡散係数の標準誤差である。右図の破線の理論値は順に2、1、0.5である。浴温を固定しても、同じ時間に粒子が広がる距離は摩擦で変わる。

.. _st-groups-fig:

.. figure:: images/stochastic_groups_diffusion.svg
   :width: 680px
   :alt: 共通の速度スケーリングでは二群の温度差が残る。局所浴では差が消え、自由粒子の拡散係数は摩擦が強いほど小さい。

   左は2群の瞬間温度を128本で平均した時系列、右は自由粒子の平均二乗変位から推定した拡散係数と理論曲線。
   左の破線は全体浴、実線は局所浴である。右の各点は1024粒子ずつの独立な16本の平均、誤差棒はその標準誤差を示す。

標準誤差の比較には、同じ自由粒子で :math:`\gamma=1` とし、平衡から始めて刻み0.05で :math:`v^2` を測った。
長さ100の独立な16本から得た平均と標準誤差は :math:`0.943\pm0.031` だった。
別に長さ1600の1本を取り、長さ100の16ブロックに分けると :math:`0.983\pm0.035` を得た。
この同じ長い軌跡の32000フレームを独立に数えると、標準誤差は0.008まで縮む。保存間隔を細かくしても、
一つ前の速度を記憶している間は、独立な情報が同じ割合で増えるわけではない。

.. _stochastic-limits:

解釈と限界
----------

二群の模型では衝突が全くないため、共通の倍率を掛けたときの温度比の保存を厳密に示せる。
実際の希薄気体の温度差は、衝突頻度、計算時間、分子内部の自由度にも依存する。
正しい正準分布を十分に標本化し、時間刻みも収束していれば、圧力や動径分布などの静的な平衡平均は、どちらの熱浴で測っても同じになる。
全運動エネルギーだけに作用する熱浴では、系自身の衝突や分子内の結合によって自由度の間でエネルギーが行き渡ることが、この条件に含まれる。
二群の模型や希薄な分子気体の短い軌跡では満たされず、圧力のような静的な量も熱浴によって変わりうる。Berendsen法は分布そのものが正準でないので、この比較から除く。
一方、各速度成分に摩擦と乱数を加えるLangevin法では、拡散や振動の減衰に浴の時間尺度 :math:`1/\gamma` が入る。
全運動エネルギーだけに結合した速度スケーリングは、通常の結合強度では輸送係数をほとんど変えないと報告されている [StBasconi]_。摩擦を弱めた軌跡や平衡化後に浴を外した軌跡で同じ量を測れば、
観測した時間相関のどこまでが熱浴に由来するかを判断できる。

関連資料
--------

* :ref:`並進と回転への熱の分配<translational-rotational-equilibration>`、:ref:`平均二乗変位と拡散係数<einstein-relation>`
* `標準状態の気体の温度制御 <https://example.quloud-platform.quemix.com/gas_laws/five_gases_avogadro.html#gas-five-thermostat>`__ では、分子の重心運動と圧力を調べている。
  `アルゴンのモル体積 <https://example.quloud-platform.quemix.com/gas_laws/argon_molar_volume.html>`__ と\ `再現用の計算条件 <https://example.quloud-platform.quemix.com/gas_laws/reproduction.html>`__\ には、単原子気体での測定と独立計算の条件がある。

参考文献
--------

* GROMACS development team, *GROMACS 2026.2 Manual*, `Stochastic dynamics <https://manual.gromacs.org/2026.2/reference-manual/algorithms/stochastic-dynamics.html>`__、`Molecular dynamics <https://manual.gromacs.org/2026.2/reference-manual/algorithms/molecular-dynamics.html>`__、`MDP options <https://manual.gromacs.org/2026.2/user-guide/mdp-options.html>`__、`Managing simulations <https://manual.gromacs.org/2026.2/user-guide/managing-simulations.html>`__。
* 確率的速度スケーリングの原論文 [MdBussi2007]_、Langevin方程式の分割積分 [MdLeimkuhler2013]_、GROMACSの確率的動力学の積分法 [StGoga2012]_。

.. [StBasconi] J\. E. Basconi and M. R. Shirts, “Effects of temperature control algorithms on transport properties and kinetics in molecular dynamics simulations,”
   *J. Chem. Theory Comput.* **9**, 2887–2899 (2013). https://doi.org/10.1021/ct400109a
.. [StGoga2012] N\. Goga, A. J. Rzepiela, A. H. de Vries, S. J. Marrink and H. J. C. Berendsen, “Efficient algorithms for Langevin and DPD dynamics,”
   *J. Chem. Theory Comput.* **8**, 3637–3649 (2012). https://doi.org/10.1021/ct3000876
