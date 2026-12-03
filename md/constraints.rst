.. _md-constraints:

MDの拘束と自由度
================

結合の伸縮を追わずに分子の並進や回転を調べたいとき、分子動力学（MD）では原子間距離を固定できる。
速い振動を取り除けば時間刻みの制限は緩む。一方、動ける方向も一つ減るので、同じ運動エネルギーを温度に換算する式の自由度が変わる。
結合を1本固定する場合から、複数の拘束が同じ原子を動かす場合へ順に考える。

**前提知識**: :ref:`速度Verlet法と熱浴<molecular-dynamics>`、:ref:`温度と運動エネルギー<temperature>`、:ref:`気体の圧力と分子の運動<gas-pressure>`。

**学習目標**:

* 最も速い振動の周期から、結合長の拘束が時間刻みの選択をどう変えるか説明する。
* SHAKE・RATTLE・LINCS・SETTLEが補正する量と、補正の精度を決める条件を区別する。
* 拘束と重心運動の扱いから自由度を数え、瞬間温度、圧力、エネルギーの変動を解釈する。

.. _constraint-time-step:

結合の伸縮周期と時間刻み
------------------------

結合の伸びを調和振動子で近似すると、換算質量 :math:`\mu` が小さく、ばね定数 :math:`k_s` が大きいほど角振動数が高い。
角振動数 :math:`\omega`、分光で使う波数 :math:`\tilde\nu`、周期 :math:`\tau` の関係は、光速を :math:`c` として

.. math::
   :label: mdc-period

   \omega=\sqrt{k_s/\mu}=2\pi c\tilde\nu,\qquad
   \tau=\frac{2\pi}{\omega}=\frac{1}{c\tilde\nu} .

例えばX–H伸縮を想定して波数を仮に :math:`3000\,{\rm cm}^{-1}` と置くと、:math:`c\simeq3.00\times10^{10}\,{\rm cm/s}` から周期は約11 fsとなる。
\ :ref:`調和振動子の速度Verlet法<md-oscillator-example>`\ が安定な範囲は :math:`0<\omega\Delta t<2` であり、
安定な範囲内でも1周期を粗く刻むほど位相とエネルギーの誤差が大きくなる。
結合を固定すると、この伸縮に由来する制限が消え、残った曲げ振動や分子間の衝突が時間刻みを制限する。

.. _holonomic-constraint:

ホロノミック拘束と拘束力の仕事
------------------------------

原子の位置 :math:`\boldsymbol r` だけで書ける等式 :math:`\sigma_k(\boldsymbol r)=0` の拘束を **ホロノミック拘束** という。ここでは時間に陽に依存しない場合だけを扱う。
原子1から2へ向かう結合ベクトルを :math:`\boldsymbol q=\boldsymbol r_2-\boldsymbol r_1`、固定する長さを :math:`d` とすると、
この拘束と許される速度は

.. math::
   :label: mdc-bond

   \sigma=\tfrac12(|\boldsymbol q|^2-d^2)=0,\qquad
   \dot\sigma=\boldsymbol q\cdot(\boldsymbol v_2-\boldsymbol v_1)=0

を満たす。相対座標の端点は半径 :math:`d` の球面を動き、相対速度はその点で球面に接する。

一般に拘束 :math:`\sigma_k=0` の法線方向の力を、Lagrange乗数 :math:`\lambda_k` で表す。
物理的なポテンシャルからの力を :math:`\boldsymbol F_i`、拘束力を :math:`\boldsymbol G_i` とすると

.. math::
   :label: mdc-equations

   m_i\ddot{\boldsymbol r}_i=\boldsymbol F_i+\boldsymbol G_i,\qquad
   \boldsymbol G_i=-\sum_k\lambda_k\nabla_i\sigma_k .

速度は拘束面に接するので、全原子への仕事率は
:math:`\sum_i\boldsymbol v_i\cdot\boldsymbol G_i=-\sum_k\lambda_k\dot\sigma_k=0` になる。
各原子の速度の向きは変わる。拘束力を取り除いた運動と同じ軌道をたどるわけではない。

.. _shake-rattle:

SHAKEの位置補正とRATTLEの速度補正
---------------------------------

拘束力を入れずに速度Verlet法で一歩進めた仮の位置を :math:`\boldsymbol r_i'` とする。
時刻 :math:`n` での拘束力を位置更新に入れると、補正は出発点での法線に沿う。
:math:`u_k=\lambda_k\Delta t^2/2` とおけば

.. math::
   :label: mdc-position-step

   \boldsymbol r_i^{n+1}=\boldsymbol r_i'
   -\frac{1}{m_i}\sum_k u_k\nabla_i\sigma_k(\boldsymbol r^n),
   \qquad \sigma_k(\boldsymbol r^{n+1})=0 .

未知量は新しい位置がすべての拘束を満たすための :math:`u_k` である [MdcShake]_。
結合1本なら、出発点の結合を :math:`\boldsymbol q`、仮の結合を :math:`\boldsymbol q'` と書き、
:math:`\boldsymbol q^{n+1}=\boldsymbol q'+t\boldsymbol q` と置ける。
:math:`1/\mu=1/m_1+1/m_2` に対して :math:`t=-u/\mu` である。
:math:`a=\boldsymbol q\cdot\boldsymbol q'` と置き、:math:`|\boldsymbol q|=d` を使うと

.. math::
   :label: mdc-shake-root

   \begin{aligned}
   d^2t^2+2at+|\boldsymbol q'|^2-d^2&=0,\\
   t&=\frac{-a+\sqrt{a^2+d^2(d^2-|\boldsymbol q'|^2)}}{d^2}.
   \end{aligned}

刻みが十分小さいとき :math:`a>0` で、示した根は仮の位置が拘束を満たせばゼロになる。
平方根の中が負なら、元の結合方向の補正だけで球面に戻る解はない。

複数の結合が原子を共有すると、1本の補正で隣の結合長も動く。SHAKEは各拘束を順に補正し、全体が
許容誤差に入るまで巡回する。各補正では式\ :eq:`mdc-shake-root`\ の2次の項を落とした線形の式を使い、
結合1本ならこの反復は示した根に収束する。許容誤差は残してよい結合のずれを指定する（GROMACSの ``shake-tol`` は相対許容誤差）。長さと長さの2乗のどちらを
規格化するかで値の意味が変わるため、出力を読むには実装の定義が要る。

RATTLE [MdcRattle]_ は、位置補正を半ステップ速度にも反映し、新しい位置で力を評価した後の速度をもう一度補正する。
1本なら仮の相対速度 :math:`\boldsymbol w'` のうち、新しい結合 :math:`\boldsymbol q^{n+1}` に平行な成分を引けばよい。

.. math::
   :label: mdc-rattle-velocity

   \boldsymbol w^{n+1}=\boldsymbol w'
   -\boldsymbol q^{n+1}\frac{\boldsymbol q^{n+1}\cdot\boldsymbol w'}{d^2} .

この操作で式\ :eq:`mdc-bond`\ の速度条件も満たされる。原子ごとの補正を逆質量に比例させると、
内部の拘束力は等大反対向きの力積になり、分子の全運動量を保つ。

.. _lincs:

LINCSの展開次数と回転の補正
---------------------------

LINCS [MdcLincs]_ は、結合間の連成を行列にまとめる。ここでは長さのずれ
:math:`g_k=|\boldsymbol q_k|-d_k` を使い、その位置微分を行に並べた行列を :math:`B`、
各座標の原子質量を対角に置いた行列を :math:`M` とする。
仮の結合 :math:`\boldsymbol q_k'` を出発点の結合方向に射影した長さが、目標長 :math:`d_k` からずれた量を :math:`b_k` とする。補正変位 :math:`\delta r` を法線に沿って選ぶと

.. math::
   :label: mdc-lincs-gram

   \delta r=-M^{-1}B^{\mathsf T}u,\qquad
   B\delta r=-b,\qquad Cu=b,\quad C=BM^{-1}B^{\mathsf T} .

:math:`C` の非対角成分は、共有原子を通じてある結合の補正が別の結合に伝わる強さである。
:math:`S_{kk}=1/\sqrt{C_{kk}}` の対角行列で規格化し、:math:`A=I-SCS` と置く。
:math:`A` の全固有値の絶対値が1未満なら

.. math::
   :label: mdc-lincs-series

   C^{-1}=S(I-A)^{-1}S=S(I+A+A^2+\cdots)S .

最高次数を上げるほど、結合を介して伝わる補正を遠くまで含められる。一方、この線形な補正で合わせたのは
元の結合への射影であり、回転した結合の実長にはずれが残る。LINCSはこの伸びを別に補正する。
GROMACSの ``lincs-order`` は級数の次数、``lincs-iter`` は回転に由来する伸びを補正する反復の回数である。
結合長だけの拘束では :math:`A` の固有値の絶対値は1未満である。角度も距離に直して固定すると拘束が三角形をつくり、
孤立した三角形でも級数の収束が遅くなる。角度の拘束が連成すると固有値が1を超えて級数が発散しうるため、
GROMACSのマニュアルはそのような分子にLINCSを使わないよう注意している。三角形の内側の連成だけに同じ次数の展開を
追加する方法はP-LINCSの論文で述べられている [MdcPLincs]_。

.. _settle:

剛体水分子のSETTLE
------------------

水分子の二つのO–H距離とH–H距離を決めると、三角形の形が決まる。
SETTLE [MdcSettle]_ はこの既知の形と質量を使い、剛体水分子の位置を解析的に補正する。
3本の距離拘束を反復して解く手間を省けるのは、水分子モデルの特定の幾何を利用するためである。

.. _constraint-degrees-of-freedom:

自由度で決まる温度と拘束力が支える圧力
--------------------------------------

:math:`N` 原子の速度成分は :math:`3N` 個ある。現在の配置で独立な速度拘束の数を :math:`N_{\rm c}`、
さらに除いた系全体の重心速度成分の数を :math:`N_{\rm com}` とすると

.. math::
   :label: mdc-temperature

   f=3N-N_{\rm c}-N_{\rm com} .

この :math:`f` を瞬間温度の式\ :eq:`md-kinetic-temperature`\ に入れ、運動エネルギーは許された運動について求める。1本の結合を固定した二原子分子には、並進3・回転2の
5自由度が残る。一般の剛体直線分子も分子軸まわりに原子を動かす自由度がないため5、非直線剛体は並進3・回転3の6である。
ただし3原子以上の直線分子は、剛体にするために両端の距離も拘束すると、拘束の勾配がすべて分子軸の方向にそろって独立にならない（:math:`C` が特異になる）ため、
距離拘束だけでは剛体にできない。
分子ごとの並進を数えた後、系全体の重心を固定した場合だけ、全体からその3成分を一度引く。

拘束力の仕事率がゼロでも、原子の位置と拘束力の内積の和 :math:`\sum_i\boldsymbol r_i\cdot\boldsymbol G_i`\ （結合1本なら :math:`-\lambda d^2`）は一般にゼロではない。そのため原子表示の
\ :ref:`ビリアル圧力<virial-pressure>`\ には拘束力が入る。運動エネルギーから温度を求める際の自由度の補正だけでは、
圧力に必要なこの力の項は得られない（\ :secref:`圧力と自由度<pressure-degrees-of-freedom>`）。

.. _constrained-vs-stiff:

硬いばねと剛体で何が変わるか
----------------------------

古典的な調和伸縮は、いくら硬くても、熱平衡では速度と伸びの二次項にそれぞれ平均 :math:`k_{\rm B}T/2` のエネルギーをもつ。
結合を固定すると両方がなくなり、独立な調和伸縮1本が担った定積熱容量 :math:`k_{\rm B}` も消える。
量子調和振動子の隣り合う準位の間隔は :math:`\hbar\omega` である。これが :math:`k_{\rm B}T` を大きく上回る場合、
量子論での\ :ref:`伸縮1モードの熱容量<phonon-heat-capacity>`\ は指数関数的に小さくなる。この温度域では、伸縮の熱励起を除く近似の方が、古典的な等分配よりもこの熱容量をよく表す。剛体近似では零点振動の空間的な広がりは失われる。

硬いばねの幅をゼロに近づける操作と、初めから拘束面上だけを動かす操作は、残りの座標の統計にも違いを生みうる。
硬いばねの極限では運動量を全空間で積分するので、残りの座標の重みは座標変換のヤコビアンで決まる。
拘束した系では接平面の運動量だけを積分するので、拘束面に制限した質量計量で決まる。
拘束した系の重みを硬いばねの極限の重みで割った比は、式\ :eq:`mdc-lincs-gram`\ の :math:`C` を使って :math:`(\det C)^{1/2}` に比例する [MdcFixman]_。
例えば質量の等しい三原子で結合2本を固定すると :math:`\det C` が結合角によるので、
二つの模型で結合角の平衡分布がずれる。

.. _constraint-accuracy:

時間刻み、拘束誤差、エネルギーのドリフト
----------------------------------------

刻みの有限性と拘束の解き残しは別々に運動へ影響する。許容誤差を緩めたりLINCSの次数を下げたりすると、
長さや速度に残った誤差によって拘束力が数値的に仕事をしうる。\ :ref:`単精度と倍精度で丸め誤差も異なる<floating-point-precision>`\ ため、
許容誤差や次数を際限なく厳しくしても、同じ割合で精度が上がるとは限らない。GROMACSのパラメータの説明は、
単精度ではLINCSの次数や反復を増やすと丸め誤差の増幅で精度がかえって落ちうると注意している。

熱浴を外した一定エネルギーの計算で、全エネルギーの振れ幅と一方向のずれ（ドリフト）を別々に測ると、
単なる振動と持続する系統的なエネルギーの増減を区別できる。\ :ref:`熱浴<stochastic-thermostats>`\ を使う場合は、拘束面の接平面にある速度成分に働かせる。
例えば全速度を同じ係数で変える操作は速度の接線条件を保つが、原子ごとに独立に加えた乱数速度は再投影が必要である。

.. _constraints-example:

説明用の事例：二原子分子のエネルギーと三原子の拘束
------------------------------------------------------

相互作用しない同種の二原子分子を考える。すべて模型単位で、両原子の質量を2、基準結合長を1とし、
原子2に :math:`+0.1`、原子1に :math:`-0.1` の一定の力を :math:`x` 方向に加える。
結合が回ると場のエネルギーが変わるため、剛体にしても積分誤差を測れる。相対座標の換算質量は1で、
ばね模型のポテンシャルと拘束模型のポテンシャルは

.. math::
   :label: mdc-model

   U_{\rm s}=200(|\boldsymbol q|-1)^2-0.1q_x,\qquad
   U_{\rm c}=-0.1q_x,\quad |\boldsymbol q|=1 .

初期の結合を :math:`(1,0,0)`、重心速度を :math:`(0.25,0,0)`、相対速度を :math:`(0.4,0.6,0)` とした。
拘束側は初速度の結合方向成分0.4を引く。ばねを速度Verlet、剛体を式\ :eq:`mdc-shake-root`\ と式\ :eq:`mdc-rattle-velocity`\ を使うRATTLEで、
時刻40まで進めた。重心の運動エネルギー（0.125）も全エネルギー :math:`E` に含めるので、相対変動幅の値は重心速度の選び方にもよる。

\ :numref:`fig-mdc-errors`\ の左は、各軌道の :math:`(\max E-\min E)/|E(0)|` である。刻み0.04でばねの変動幅は
:math:`5.37\times10^{-2}`、拘束では :math:`6.88\times10^{-5}` になった。同じ軌道で
:math:`[E(t)-E(0)]/|E(0)|` に直線を当てた傾きはそれぞれ :math:`-4.65\times10^{-7}`、
:math:`+3.10\times10^{-8}`\ （模型時間の逆数）である。有限区間の小さな傾きから長時間のドリフトは断定できない。

.. figure:: images/md_constraint_errors.svg
   :name: fig-mdc-errors
   :width: 680px
   :alt: 時間刻みを小さくするとエネルギーの変動幅が減る。級数の次数を上げた場合、結合2本に比べて三角形の誤差はゆっくり減る。

   左は二原子分子の全エネルギーの相対変動幅。右は三原子で級数を打ち切ったときに残る、線形化した拘束（結合方向のずれ）の相対誤差。

右図は正三角形の頂点に同じ質量の原子を置き、座標を一様に0.1 %引き伸ばしたときの線形補正である。
2辺を拘束する場合と、角度も固定するため3辺とも拘束する場合について、式\ :eq:`mdc-lincs-series`\ の最高次数を変えた。
補正後の結合方向のずれのノルムを補正前の値で割ると、4次で2本は :math:`9.77\times10^{-4}`、三角形は :math:`3.125\times10^{-2}` である。
この初期のずれは、2本では固有値 :math:`-1/4`、三角形では :math:`-1/2` に属する :math:`A` の固有ベクトルである。
どちらも絶対値が最大の固有値（2本では :math:`\pm1/4` の一方）なので、最高次数を一つ上げるたびに、残差は直前の次数での値の1/4、1/2に減る。三角形に追加の展開を行う実装の誤差とは区別する。

温度の推定値は、軌道の時間平均とは別に、同じ二原子模型の速度の標本平均から求めた。
結合が :math:`x` 軸を向いた配置で、正準分布から速度を独立に10万組生成した。
:math:`k_{\rm B}T=1` で各原子の各速度成分の分散を :math:`1/2` とし、系の重心速度は除かない。
ばね側は6自由度で :math:`\langle T_{\rm kin}\rangle/T=0.9974`、拘束側は相対速度の結合方向成分を落とした上で
5自由度で割ると0.9987となる。同じ拘束側の運動エネルギーを6自由度で割ると0.8322となり、
等分配から予想される比 :math:`5/6\approx0.833` と統計誤差の範囲で一致する。

.. _constraints-limits:

解釈と限界
----------

伸縮を消すと、その結合の\ :ref:`振動スペクトル<vibrational-spectra>`\ は得られない。
結合の切断を伴う反応や、伸縮を介した熱輸送を調べる場合も、その自由度を凍結した軌道では機構を追えない。
第一原理MDで結合の振動や反応そのものを調べるときは、通常、対象の結合を自由に動かす。

模型で許された時間刻みは、他の力場の速い衝突や曲げ振動を含んでいない。さらに、剛体にしても
\ :ref:`並進と回転の間の熱平衡<translational-rotational-equilibration>`\ にはエネルギーを交換する相互作用が要る。
独立な分子の速度標本で等分配を確かめた結果は、1本の孤立分子の時間平均が同じ温度に達することを意味しない。

関連資料
--------

* :ref:`md-temperature-example`
* `標準状態の5種の気体 <https://example.quloud-platform.quemix.com/gas_laws/five_gases_avogadro.html>`_ と
  `拘束を含む計算条件 <https://example.quloud-platform.quemix.com/gas_laws/reproduction.html>`_

参考文献
--------

* GROMACS development team, `Constraint algorithms <https://manual.gromacs.org/2026.2/reference-manual/algorithms/constraint-algorithms.html>`_.
* 古典分子動力学と拘束系の統計についてはAllenとTildesleyの教科書 [RdfAllenTildesley2017]_。

.. [MdcShake] J.-P. Ryckaert, G. Ciccotti and H. J. C. Berendsen, “Numerical integration of the cartesian equations of motion of a system with constraints: molecular dynamics of n-alkanes,”
   *J. Comput. Phys.* **23**, 327–341 (1977), `doi:10.1016/0021-9991(77)90098-5 <https://doi.org/10.1016/0021-9991(77)90098-5>`__.
.. [MdcRattle] H. C. Andersen, “Rattle: a “velocity” version of the shake algorithm for molecular dynamics calculations,”
   *J. Comput. Phys.* **52**, 24–34 (1983), `doi:10.1016/0021-9991(83)90014-1 <https://doi.org/10.1016/0021-9991(83)90014-1>`__.
.. [MdcLincs] B. Hess, H. Bekker, H. J. C. Berendsen and J. G. E. M. Fraaije, “LINCS: a linear constraint solver for molecular simulations,”
   *J. Comput. Chem.* **18**, 1463–1472 (1997), `doi:10.1002/(SICI)1096-987X(199709)18:12%3C1463::AID-JCC4%3E3.0.CO;2-H <https://doi.org/10.1002/(SICI)1096-987X(199709)18:12%3C1463::AID-JCC4%3E3.0.CO;2-H>`__.
.. [MdcPLincs] B. Hess, “P-LINCS: a parallel linear constraint solver for molecular simulation,”
   *J. Chem. Theory Comput.* **4**, 116–122 (2008), `doi:10.1021/ct700200b <https://doi.org/10.1021/ct700200b>`__.
.. [MdcSettle] S. Miyamoto and P. A. Kollman, “Settle: an analytical version of the SHAKE and RATTLE algorithm for rigid water models,”
   *J. Comput. Chem.* **13**, 952–962 (1992), `doi:10.1002/jcc.540130805 <https://doi.org/10.1002/jcc.540130805>`__.
.. [MdcFixman] M. Fixman, “Classical statistical mechanics of constraints: a theorem and application to polymers,”
   *Proc. Natl. Acad. Sci. USA* **71**, 3050–3053 (1974), `doi:10.1073/pnas.71.8.3050 <https://doi.org/10.1073/pnas.71.8.3050>`__.
