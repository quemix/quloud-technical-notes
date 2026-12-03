.. _vibrational-spectra:

双極子の揺らぎから求める振動スペクトル
======================================

分子が振動すると、その周期に合わせて電荷の分布も動く。原子の往復運動の周期から振動数が分かる。一方、どの振動が赤外光を吸収するかは、
振動に伴って分子の双極子がどう変わるかで決まる。
双極子の軌跡から振動の周期を読むことと、吸収の強さを比べることには、それぞれ異なる条件が要る。

**前提知識**: :ref:`molecular-dynamics`、:ref:`md-force-evaluation`、:ref:`statistical-ensembles`、:ref:`ph-normal-modes`、:ref:`temperature`

**学習目標**:

* 分子の基準振動に対して、双極子の変化と対称性から赤外活性を判定する。
* 自己相関関数から得るスペクトルの位置・面積を、観測時間と初期条件を踏まえて解釈する。
* 非調和性による振動数の変化と、Car–Parrinello法の電子の仮想質量による変化を区別する。

.. _molecular-normal-modes:

分子の基準振動と剛体運動
------------------------

孤立分子の安定な平衡配置のまわりで、各原子の微小変位を考える。
結晶の\ :ref:`動力学行列<dynamical-matrix>`\ と同じように、エネルギーの二階微分
:math:`K_{i\alpha,j\beta}` を質量で重み付けする。原子番号を :math:`i,j`、直交座標成分を
:math:`\alpha,\beta`、質量を :math:`m_i` とすると、振動の角振動数と基準座標は

.. math::
   :label: irx-modes

   D_{i\alpha,j\beta}=\frac{K_{i\alpha,j\beta}}{\sqrt{m_i m_j}},
   \qquad D\boldsymbol e_k=\omega_k^2\boldsymbol e_k,\qquad
   Q_k=\sum_{i\alpha}e_{k,i\alpha}\sqrt{m_i}\,\delta r_{i\alpha}

で定まる。固有ベクトルは実数で正規直交とした。分子中の :math:`N` 原子の変位には
剛体並進の3自由度と、一般の非直線分子なら剛体回転の3自由度が含まれる。
直線分子では軸まわりに回しても原子位置が変わらず、独立な回転は二つである。
これらを除いた振動自由度は、非直線分子で :math:`3N-6`、直線分子で :math:`3N-5` となる。
エネルギーまたは力の\ :ref:`有限差分<finite-difference-formulas>`\ を使えば、軌跡を計算せずにこの行列を組み立てられる。

例えば直線状のO–C–Oでは、軸方向の二つの伸縮に、軸と直交する二方向の屈曲を合わせて4自由度になる。
孤立した直線分子では二方向の屈曲が等価で、同じ振動数を持つ。スペクトルでは同じ位置に二つの寄与が重なる。

.. _ir-selection-rule:

赤外の選択則：振動で双極子が変わる条件
--------------------------------------

赤外光の電場と分子が電気双極子を通して相互作用するとき、吸収にはその向きの双極子の変化が要る。
基準座標で分子の双極子モーメント :math:`\boldsymbol\mu` を一次まで展開すると

.. math::
   :label: irx-dipole

   \boldsymbol\mu=\boldsymbol\mu_0+\sum_k\boldsymbol d_k Q_k+O(Q^2),
   \qquad \boldsymbol d_k=
   \left(\frac{\partial\boldsymbol\mu}{\partial Q_k}\right)_0.

:math:`\boldsymbol d_k` がゼロでないモードが、この近似で赤外活性である。
CO₂の対称伸縮では両方のC–O結合が同時に同じだけ伸び、中心のCを通る反転対称性を保つ。
反転で符号が変わる双極子はこの配置でゼロなので、対称伸縮には一次の赤外吸収がない。
逆対称伸縮では一方が伸びると他方が縮み、分子軸に沿う双極子が変わる。
屈曲では軸に垂直な双極子が変わる。Raman活性は、振動に伴う分極率の変化で決まる。

.. _ir-intensity:

赤外強度と偏光方向
------------------

光の電場の単位ベクトルを :math:`\hat{\boldsymbol e}` とすると、一つの基準振動の吸収帯の
積分強度は :math:`|\hat{\boldsymbol e}\cdot\boldsymbol d_k|^2` に比例する。気相で分子の向きが等方的なら
方向平均は :math:`|\boldsymbol d_k|^2/3` となる。共通の因子を省いた赤外強度 :math:`A_k` は

.. math::
   :label: irx-intensity

   A_k\propto|\boldsymbol d_k|^2

である [IrWilson]_ 。モード間で比較するには\ :eq:`irx-modes`\ と同じ質量重み付きの規格化を使う。
縮重した振動が分離できない場合、観測されるのはそれらの積分強度の和である。

.. _time-correlation-function:

同じ運動が続く時間を測る自己相関関数
------------------------------------

軌跡では、分子の向きや振動の位相が時々刻々と変わる。それでも、ある時刻の双極子が
一周期後の双極子と同じ向きを向きやすければ、二つの内積に周期が残る。
定常状態で二つの量を時間差 :math:`\tau` だけ離して測り、その積をアンサンブル平均したものを時間相関関数と呼ぶ。
同じ量を二度測る双極子の自己相関関数は

.. math::
   :label: irx-correlation

   \delta\boldsymbol\mu(t)=\boldsymbol\mu(t)-\langle\boldsymbol\mu\rangle,
   \qquad C(\tau)=\langle\delta\boldsymbol\mu(t)\cdot
                         \delta\boldsymbol\mu(t+\tau)\rangle

である。平均は平衡分布から選んだ初期状態にわたって取る。十分に状態を巡る定常軌跡なら、
時刻の原点をずらして平均することもできる。調和的で互いに独立な振動では、長い1本の軌跡で位相を
平均しても、各モードに最初に配ったエネルギーは変わらない。

.. _power-spectrum:

パワースペクトルから赤外吸収へ
------------------------------

自己相関関数を時間差についてフーリエ変換すると、双極子の揺らぎがどの振動数にどれだけあるかが分かる。
両側の角振動数を使い、符号と規格化を次のように取る。観測時間を :math:`L` とすると、
Wiener–Khinchinの定理から

.. math::
   :label: irx-spectrum

   S_{\mu}(\omega)=\int_{-\infty}^{\infty}C(\tau)e^{-i\omega\tau}\,\mathrm d\tau
   =\lim_{L\to\infty}\frac1L\left\langle
   \left|\int_0^L\delta\boldsymbol\mu(t)e^{-i\omega t}\,\mathrm dt\right|^2
   \right\rangle .

ここで絶対値の二乗はベクトルの各成分の二乗絶対値の和である。時間原点をずらした相関を
変換する方法と、双極子の軌跡を直接変換して二乗する方法は、この同じスペクトルを推定する。

有限の軌跡でもこの対応を確かめられる。平均を引いた :math:`n` 個の双極子を :math:`\boldsymbol x_j` とし、
遅れ :math:`\ell` について、両時刻が軌跡内にある組だけを足す。すべての遅れで同じ :math:`n` で割れば、

.. math::
   :label: irx-discrete-correlation

   C_\ell=\frac1n\sum_{j=0}^{n-1-\ell}\boldsymbol x_j\cdot\boldsymbol x_{j+\ell},
   \qquad C_{-\ell}=C_\ell\quad(0\le\ell<n).

双極子の離散フーリエ変換の絶対値二乗を展開し、時刻差 :math:`\ell` ごとに項をまとめると、
一定の規格化因子を除いて、この相関列の離散フーリエ変換に一致する。FFTで相関を求めるときに列の長さをゼロ埋めで :math:`2n` にしておくと、
軌跡の末尾と先頭をまたぐ偽の時刻対が入らない。

光の吸収には双極子の揺らぎに加えて振動数の重みが付く。古典的な熱平衡の線形応答では、
電場に応答する分極の散逸成分は揺動散逸定理により :math:`\omega S_{\mu}(\omega)/(k_{\rm B}T)` に比例する。
さらに吸収パワーには電場の振動数が掛かる。一定の密度・温度で屈折率の周波数依存を無視すれば、
古典的な吸収係数の周波数依存性は

.. math::
   :label: irx-absorption

   \alpha(\omega)\propto \frac{\omega^2}{k_{\rm B}T}\,S_\mu(\omega)

となる [IrSilvestrelli]_ 。等方系の係数や体積による規格化を省いている。
:math:`S_\mu` 自体を縦軸にした図と吸収の図とでは、異なる振動数の帯を比較したときの面積比が変わる。

.. _finite-trajectory-resolution:

有限時間によるピーク幅と窓関数
------------------------------

間隔 :math:`\Delta t` で保存した :math:`n` 点の軌跡では、離散フーリエ変換の観測時間は
:math:`L=n\Delta t` である。波数 :math:`\tilde\nu` を用いる分光の単位では、光速を :math:`c` として

.. math::
   :label: irx-resolution

   \tilde\nu=\frac{\omega}{2\pi c},\qquad
   \Delta\tilde\nu=\frac{1}{cL},\qquad
   \tilde\nu_{\rm Nyquist}=\frac{1}{2c\Delta t}.

近い二つの振動を判別するには長い観測時間が要る。時間間隔を粗くすると高い振動数は
ナイキスト上限を超え、低い振動数に折り返される。MDを細かく積分しても、保存した点がまばらならこの上限は低い。

有限長の軌跡をそのまま切り出す（矩形窓）と、端点で位相がつながらない振動のパワーは周囲の波数に漏れる。
端をなだらかにゼロへ下げるHann窓は、遠くへの漏れを抑える代わりに、主ピークを広げる。
異なる窓で帯の面積を比較するときは、窓の二乗和でパワーを規格化する。規格化しても、窓と観測時間で決まるピークの幅は異なる。
ゼロを付け足して変換点を増やすと曲線を細かく描けるが、独立な振動を分離する時間情報は増えない。

.. _peak-height-equipartition:

熱平均を取るとピークの面積が赤外強度になる
------------------------------------------

一つの調和振動について、質量重み付き座標を :math:`Q(t)=Q_0\cos(\omega_k t+\phi)` と書く。
初期位相 :math:`\phi` を一様に平均すると和の位相で振動する項が消え、時間差に依存する項が残る。
:math:`\delta\boldsymbol\mu=\boldsymbol d_k Q` だから

.. math::
   :label: irx-oscillator-acf

   \langle Q(t)Q(t+\tau)\rangle_\phi=\frac{Q_0^2}{2}\cos(\omega_k\tau),
   \qquad C_k(\tau)=|\boldsymbol d_k|^2\langle Q^2\rangle_\phi\cos(\omega_k\tau).

同じ余弦のフーリエ変換が、正と負の角振動数に対となる線を作る。正の周波数のピーク面積は
:math:`|\boldsymbol d_k|^2\langle Q^2\rangle_\phi` に比例する。

.. math::
   :label: irx-oscillator-lines

   S_{\mu,k}(\omega)=\pi|\boldsymbol d_k|^2\langle Q^2\rangle_\phi
       [\delta(\omega-\omega_k)+\delta(\omega+\omega_k)].

さらに古典的な熱平衡で平均すると、\ :eq:`temp8`\ の等分配から調和振動の
ポテンシャルエネルギーの平均は :math:`\omega_k^2\langle Q^2\rangle/2=k_{\rm B}T/2` である。
\ :eq:`irx-absorption`\ の :math:`\omega^2` がこの :math:`\langle Q^2\rangle` の振動数依存性をちょうど打ち消す。
その結果、吸収帯の面積は\ :eq:`irx-intensity`\ の :math:`|\boldsymbol d_k|^2` に比例する。

1本の短い定エネルギー（NVE）軌跡では、各モードに入ったエネルギーが異なり、ピークの面積比にもその差が現れる。
高さにはさらに線幅、窓関数、離散波数に対するピーク位置が効く。熱平衡でも、
線形状と幅が異なる二つの帯の強度を比べるには、それぞれの面積が必要である。

.. _anharmonic-features:

非調和性と基本振動数
--------------------

平衡構造での曲率から求めた調和振動数と、量子準位の基底状態から第一励起状態への
エネルギー差を :math:`hc` で割った基本波数は、非調和なポテンシャルでは一般に異なる。
古典MDでは振動の周期が振幅に依存する。双極子に :math:`Q_1Q_2` のような項があると、
二つの余弦の積から和と差の周波数（結合音・差音）が現れる。非調和な力によるモード間の結合でもスペクトルは変わる。

二つのモードで :math:`\omega_1\approx2\omega_2` のとき、ポテンシャルの :math:`Q_1Q_2^2` の項を介して
エネルギーをやりとりできる。量子論で近接した同じ対称性の基本音と倍音などの準位が混ざり、
線の位置と強度が変わる現象をFermi共鳴という [IrFermi]_ 。

.. _cp-frequency-shift:

Car–Parrinello法の仮想質量と振動数
-----------------------------------

:ref:`Car–Parrinello法<cpmd-lagrangian>`\ では、電子軌道を仮想質量 :math:`\mu_{\rm e}` を持つ
力学変数として伝播する [MdCarParrinello1985]_ 。軌道が原子核の動きに追随すると、
仮想的な電子の運動エネルギーにも核速度の二乗に比例する成分が生じる [IrTangney]_ 。
この成分を一つのモードの正の質量補正 :math:`\Delta M` で近似し、ばね定数 :math:`K` が同じとすれば

.. math::
   :label: irx-cp-frequency

   \frac{\omega_{\rm CP}}{\omega_{\rm BO}}
   \simeq\sqrt{\frac{K/(M+\Delta M)}{K/M}}
   =\left(1+\frac{\Delta M}{M}\right)^{-1/2}.

:math:`M` はこのモードを実変位で書いたときの核の有効質量である。軌道がどれほど核に追随するかで
補正量は変わり、電子の仮想質量そのものを各核に足す計算にはならない。
同じ核配置・初速度・電子状態の条件でBorn–Oppenheimer MD（BOMD）と比べ、
時間刻みに対する収束と仮想質量への依存を調べると、初期振幅による非調和シフトと、
軌道が核に追随して生じる質量補正による振動数の低下を切り分けられる。

.. _vibrational-spectra-example:

説明用の事例：O–C–Oの四つの振動
----------------------------------

選択則と熱平均を別々に調べるため、向きを固定した直線3原子分子の小振幅模型を使う。
O、C、Oの質量を16、12、16 u、部分電荷を :math:`(-1,+2,-1)e` とする。
屈曲二方向・対称伸縮・逆対称伸縮の調和波数は順に725、725、1330、2225 cm⁻¹とした。
これらは模型の設定値である。屈曲には軸と直交する二方向、伸縮には分子軸を選ぶ。
各方向で質量重み付き変位の3成分を並べると、対称伸縮は :math:`(-1,0,1)/\sqrt2`、
他の3モードは :math:`(-1/\sqrt{16},2/\sqrt{12},-1/\sqrt{16})` を長さ1に規格化したベクトルになる。
重心の並進も分子の回転も含まない。

部分電荷を :math:`z_i e` とすると、座標の変位から双極子への変換は

.. math::
   :label: irx-model-charge

   \delta\boldsymbol\mu=\sum_i z_i e\,\delta\boldsymbol r_i,\qquad
   \boldsymbol d_k=\sum_i\frac{z_i e}{\sqrt{m_i}}\boldsymbol e_{k,i}.

対称伸縮では両端の酸素の寄与が相殺する。他の3モードでは
:math:`|\boldsymbol d_k|^2=(2/16+4/12)e^2/{\rm u}=(11/24)e^2/{\rm u}` である。
したがって熱平衡での屈曲帯と逆対称伸縮帯の面積比は、屈曲の二方向を足して2になる。

**同じ軌跡を違う長さで観測する。** 調和ポテンシャル :math:`\sum_k\omega_k^2Q_k^2/2` の運動方程式を
時間刻み0.25 fsの速度Verlet法で進め、毎ステップの双極子を保存した。初期変位はゼロ、四つの
質量重み付き初速度は等しい。双極子の平均を引き、窓を掛けてフーリエ変換し、各成分のパワーを足して
角振動数の二乗を掛けた。縦軸には吸収に共通の係数を省いた。

.. figure:: images/ir_finite_spectrum.svg
   :name: fig-ir-finite-spectrum
   :width: 600px
   :alt: 双極子には屈曲と逆対称伸縮が現れ、対称伸縮は座標にだけ現れる。短い軌跡では屈曲帯が広がる。

   上段は2.048 ps、Hann窓。実線は双極子、破線は対称伸縮の座標に同じ振動数の重みを掛けたもの。
   各曲線をその最大値で規格化した。下段は屈曲帯の拡大（対数軸）で、各系列を帯の最大値で割った。
   丸と点は短時間と長時間のHann窓、四角は長時間の矩形窓。記号は離散変換の波数を示す。

:numref:`fig-ir-finite-spectrum`\ の上段の破線は、1330 cm⁻¹付近で対称伸縮が実際に励起されていることを示す。
その位置に実線の帯がないのは、両端の電荷の寄与が相殺するためである。
短い軌跡で座標自体がほとんど振動していなければ、双極子にピークが見えなくても赤外不活性とは判定できない。
下段では、2048点（0.512 ps）から8192点（2.048 ps）へ伸ばすと、波数の間隔が65.15から16.29 cm⁻¹に縮む。
同じ長さで比べると、Hann窓では矩形窓より中心から離れた成分が小さい。

**初速度による高さと面積の違い。** 屈曲二方向の初速度をともに :math:`v_{\rm b}`、
逆対称伸縮の初速度を :math:`v_{\rm a}` とした。対称伸縮の速度は双極子に寄与しない。
2.048 psの同じHann窓で、440〜1020 cm⁻¹と1900〜2600 cm⁻¹の区間について
吸収スペクトルの最大値を読んだ。面積は、同じ吸収スペクトルの各点の値に波数間隔を掛けて区間内で足した。

.. list-table:: 屈曲帯 / 逆対称伸縮帯（初期変位はすべてゼロ）
   :header-rows: 1

   * - 初速度の比 :math:`v_{\rm b}/v_{\rm a}`
     - 高さの比
     - 面積の比
   * - 1/2
     - 0.429
     - 0.498
   * - 1
     - 1.714
     - 1.994
   * - 2
     - 6.856
     - 7.975

どの行も双極子の変化率は同じだが、特定のモードに最初に入れた運動エネルギーに応じてどちらの比も変わる。
熱平衡を調べるには、初期座標と初速度の両方を古典正準分布から独立に選ぶ。
各モードの :math:`\omega_k Q_k` と :math:`\dot Q_k` を分散 :math:`k_{\rm B}T` の独立な正規乱数で与え、
各軌跡を同じ時間だけNVEで進めた。

.. figure:: images/ir_ensemble_areas.svg
   :name: fig-ir-ensemble
   :width: 590px
   :alt: 独立な初期条件ごとに面積を足すと、屈曲帯と逆対称伸縮帯の比は4096本で1.998となる。

   実線は、左からその本数までに得た屈曲帯の総面積を逆対称伸縮帯の総面積で割った値。
   破線は等分配と二重縮重から得た面積比。横軸は対数目盛。

:numref:`fig-ir-ensemble`\ の面積比は1本目で4.41、64本で2.11、4096本で1.998となる。
各軌跡で求めた比の平均ではなく、スペクトルを平均した後の面積比を計算した。
単一の初期条件を長く伝播するだけでは、この調和模型のモード間にエネルギーの再配分は起こらない。

**非調和項を加える。** 逆対称伸縮だけに正の四次項を加えると、大振幅で復元力が強くなる。
任意のエネルギー単位 :math:`E_*` に対して、:math:`q=\omega_{\rm a}Q_{\rm a}/\sqrt{E_*}`、
:math:`U_{\rm a}/E_*=q^2/2+\lambda q^4/4` と置いた。:math:`q(0)=0`、
:math:`\dot Q_{\rm a}(0)=1.5\sqrt{E_*}` で同じ軌跡長を使うと、帯内で最大となる離散波数は
:math:`\lambda=0` の2231 cm⁻¹から :math:`\lambda=0.08` の2362 cm⁻¹へ移る。
この値は与えた振幅における古典運動の結果である。

.. _vibrational-spectra-limits:

解釈と限界
----------

実験の吸収線と比較する際には、どの振動数を測ったかをそろえる。平衡構造のヘッセ行列からは調和振動数、
古典MDからは軌跡中の振幅と温度に応じたピーク、気相分子の分光からは量子準位間の遷移波数が得られる。
古典的な原子核は零点振動を持たず、特に :math:`k_{\rm B}T\ll\hbar\omega_k` のモードでは熱分布が量子系と大きく異なる。
古典相関関数に掛ける量子補正因子にも近似がある [IrRamirez]_ 。

分子が回転すると、分子内の電荷配置が同じでも実験室系での双極子の向きが変わる。
分子固定系での振動の解析と、回転を含む気相の測定では、相関関数に入る運動が異なる。
また、無限に繰り返す結晶の\ :ref:`分極<periodic-polarization>`\ は、有限分子の部分電荷と位置の積をそのまま足しても定まらない。

関連資料
--------

* :ref:`md-force-evaluation`、:ref:`ph-normal-modes`、:ref:`periodic-polarization`
* `CO₂の赤外スペクトル <https://example.quloud-platform.quemix.com/co2_ir/ir_spectrum.html>`__ ではBOMDとCar–Parrinello法を同じ初期条件で比較している。

参考文献
--------

* D\. A. McQuarrie, *Statistical Mechanics*, University Science Books. 平衡の時間相関関数。

.. [IrWilson] E\. B. Wilson, Jr., J. C. Decius and P. C. Cross, *Molecular Vibrations* (McGraw-Hill, 1955).
.. [IrSilvestrelli] P\. L. Silvestrelli, M. Bernasconi and M. Parrinello, “Ab initio infrared spectrum of liquid water,” *Chem. Phys. Lett.* **277**, 478–482 (1997). https://doi.org/10.1016/S0009-2614(97)00930-5
.. [IrFermi] E\. Fermi, “Über den Ramaneffekt des Kohlendioxyds,” *Z. Phys.* **71**, 250–259 (1931). https://doi.org/10.1007/BF01341712
.. [IrTangney] P\. Tangney and S. Scandolo, “How well do Car–Parrinello simulations reproduce the Born–Oppenheimer surface? Theory and examples,” *J. Chem. Phys.* **116**, 14–24 (2002). https://doi.org/10.1063/1.1423331
.. [IrRamirez] R\. Ramírez, T. López-Ciudad, P. Kumar P and D. Marx, “Quantum corrections to classical time-correlation functions: Hydrogen bonding and anharmonic floppy modes,” *J. Chem. Phys.* **121**, 3973–3983 (2004).
