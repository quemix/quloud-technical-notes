.. _scf-convergence:

SCFの収束と密度の混合
=====================

電子密度からポテンシャルを作り、軌道を解き直すと、初めに置いた密度とは少し違う密度が返ってくる。
その差を次の入力にどれだけ戻すかで、計算が解に近づくことも、二つの密度の間を行き来することもある。
この反復を波長ごとに調べると、金属の大きなセルで混合が難しくなる理由が分かる。エネルギーの変化が小さくなった後も、圧力を求めるにはどこまで密度を収束させる必要があるだろうか。

**前提知識**: :ref:`Kohn–Sham方程式<kohn-sham-dft>`、:ref:`基底の打ち切り<basis-set-cutoff>`、:ref:`金属の占有とスメアリング<metal-bz-integration>`。

**学習目標**:

* 自己無撞着計算（SCF）の残差を定義し、密度誤差の各成分が縮む条件を求める。
* 長波長の密度揺らぎを抑える前処理と、反復の履歴から補正を選ぶ混合法の働きを説明する。
* エネルギーと力・応力の誤差の次数を区別し、目的の量に必要な収束精度を判断する。
* 局在基底の初期推定の作り方を説明し、初期値を変えたときの反復回数と到達した解を比較する。

.. _scf-fixed-point:

入力密度、出力密度、残差
------------------------

イオンの位置、セル、電子数を固定する。入力密度 :math:`n` からKohn–Sham方程式を一度解いて
出力密度を作る操作を :math:`F` と書く。反復 :math:`i` で計算できる差が残差 :math:`R_i` である。

.. math::
   :label: scf-map

   n_{\rm out}=F[n_i],\qquad R_i=F[n_i]-n_i,\qquad F[n_*]=n_* .

求めたい密度 :math:`n_*` はこの写像の不動点である。誤差 :math:`e_i=n_i-n_*` は解を知らないと測れないが、
残差は出力と入力だけで測れる。どちらの密度も同じ数の電子を含むため、残差の空間積分はゼロになる。

ここでは（Hartree）原子単位を使い、クーロン核は波数表示で :math:`4\pi/G^2` となる。入力密度をわずかに変えると、有効ポテンシャルは
:math:`\delta v_{\rm eff}=K\delta n` だけ変わる。核 :math:`K=\delta(v_{\rm H}+v_{\rm xc})/\delta n` には
Hartree項と交換相関項が入る。独立粒子の静的応答 :math:`\chi_0` はこのポテンシャル変化を出力密度の変化に写す。
解の近くで一次まで取れば、

.. math::
   :label: scf-response

   \delta n_{\rm out}=\chi_0 K\delta n,\qquad
   R_i\simeq -D e_i,\qquad D=I-\chi_0 K .

:math:`I` は恒等演算子である。Hartree項だけを残してクーロン核を :math:`v` とすると、
ポテンシャルに作用する誘電行列は :math:`\varepsilon=I-v\chi_0` となる（乱雑位相近似）。
密度に作用する :math:`D` では積の順序が逆になる。一様な系の各波数では両者は同じ数になる。

.. _linear-mixing:

線形混合で誤差が縮む条件
------------------------

残差の一定割合 :math:`\alpha` を入力に戻す方法を **線形混合** という。
式\ :eq:`scf-response`\ を代入すると、誤差の更新は

.. math::
   :label: scf-simple

   n_{i+1}=n_i+\alpha R_i,\qquad e_{i+1}\simeq(I-\alpha D)e_i

となる。:math:`D` が対角化でき、その固有値がすべて実数で正とする。:math:`\chi_0` が負の半定値で :math:`K` が正の半定値なら、
:math:`D` は対称行列 :math:`I+(-\chi_0)^{1/2}K(-\chi_0)^{1/2}` と相似なので、この仮定が成り立つ。固有値 :math:`\lambda` に沿う誤差は
1回で :math:`1-\alpha\lambda` 倍になる。この数が負なら符号が反転し、絶対値が1以上なら誤差は減衰しない。
すべての成分が減衰する条件は :math:`0<\alpha<2/\lambda_{\max}` である。

最大と最小の固有値の成分が同じ絶対値で縮むように選ぶと、1回あたりの縮小率の最大値 :math:`\max_\lambda|1-\alpha\lambda|` が最小になる。
:math:`1-\alpha\lambda_{\min}=-(1-\alpha\lambda_{\max})` を解けば

.. math::
   :label: scf-condition

   \alpha_{\rm opt}=\frac{2}{\lambda_{\max}+\lambda_{\min}},\qquad
   \rho_{\rm opt}=\frac{\kappa-1}{\kappa+1},\quad
   \kappa=\frac{\lambda_{\max}}{\lambda_{\min}} .

:math:`\rho_{\rm opt}` は、このとき最も遅い成分が1回の更新で縮む割合である。
固有値の比 :math:`\kappa` が大きいと、小さな混合割合で振動を止めても小さな固有値に対応する誤差は1回の更新でほとんど減らない。
これは線形化した反復の性質で、初期密度が解から遠い場合の収束を保証する条件ではない。

.. _charge-sloshing:

電荷のスロッシングとKerker型の前処理
------------------------------------

金属のセルの片側に電子がわずかに偏ると、長距離のHartreeポテンシャルが次の反復で電子を反対側に押し戻す。
偏りが向きを変えながら過大に補正される振動を **電荷のスロッシング** と呼ぶ。
3次元の一様金属で交換相関核を省き、長波長の応答をThomas–Fermi近似で表そう。
:math:`G=|\boldsymbol G|>0`、遮蔽波数を :math:`k_{\rm TF}`\ （:math:`k_{\rm TF}^2=4\pi g(E_{\rm F})`、:math:`g(E_{\rm F})` は単位体積あたりのFermi準位の状態密度）とすると

.. math::
   :label: scf-metal-kernel

   v(G)=\frac{4\pi}{G^2},\quad \chi_0(G)\simeq-\frac{k_{\rm TF}^2}{4\pi},
   \qquad D(G)\simeq 1+\frac{k_{\rm TF}^2}{G^2} .

長さ :math:`L` の方向の最小波数は :math:`2\pi/L` である。セルを2倍にすると、その成分の :math:`D-1` は4倍になる。
一方、ギャップのある一様な絶縁体を模した長波長応答 :math:`\chi_0(G)\propto-G^2` なら、この発散は起こらない。

Kerker型の前処理 [ScfKerker]_ は、混合前の残差を波数ごとに重み付けする。

.. math::
   :label: scf-kerker-factor

   n_{i+1}(G)=n_i(G)+\alpha P(G)R_i(G),\qquad
   P(G)=\frac{G^2}{G^2+q_0^2} .

:math:`q_0` はどの波長から補正を抑えるかを決める逆長さである。
上の金属模型では :math:`q_0=k_{\rm TF}` と置くと :math:`P(G)D(G)=1` になり、全波長で誤差が同じ割合で縮む。
電子数を担う :math:`G=0` 成分は初めから固定しておく。

.. _pulay-mixing:

Pulay混合で過去の残差を打ち消す
-------------------------------

複数の方向の誤差が混じると、一つの残差からは解の方向を決めにくい。
PulayのDIIS（direct inversion in the iterative subspace） [ScfPulay]_ を密度混合に用いると、
過去の入力と出力から次の入力を組み立てられる。同じ考え方は、それ以前にAnderson混合 [ScfAnderson]_ として示されている。

履歴にある入力を :math:`n_j`、残差を :math:`R_j` とする。係数 :math:`c_j` の和を1に保てば、
線形化した写像では、組み合わせた密度での残差は残差の同じ組み合わせになる。
実数の密度に対し、残差の内積行列を :math:`B_{jk}=\langle R_j,R_k\rangle` と定める。
残差のノルムの2乗の半分に制約項を加えた量は

.. math::
   :label: scf-diis-minimum

   \mathcal L=\tfrac12 c^{\mathsf T}Bc-\eta(\boldsymbol 1^{\mathsf T}c-1)

である。:math:`\boldsymbol 1` は全成分が1の列ベクトル、:math:`\eta` はLagrange乗数である。
:math:`c` と :math:`\eta` で微分すると、求める係数と次の入力は

.. math::
   :label: scf-diis-update

   Bc=\eta\boldsymbol 1,\qquad \boldsymbol 1^{\mathsf T}c=1,\qquad
   n_{i+1}=\sum_j c_j(n_j+\alpha R_j)

となる。似た残差だけが履歴に残ると係数を決めにくくなるため、履歴の長さや線形従属の扱いも反復に効く。
この混合法と、不完全な基底による\ :ref:`Pulay応力<pulay-stress>`\ は、同じ人名を含む別の概念である。

.. _broyden-mixing:

Broyden混合で密度の応答を見積もる
---------------------------------

Broyden法 [ScfBroyden]_ は残差の変化を使ってヤコビ行列の近似を更新する。例えば :math:`D=-\partial R/\partial n` の
近似 :math:`H_i` を使い、:math:`H_i s_i=R_i` を解いて密度を :math:`s_i` だけ進める。
次に測った残差との差を :math:`y_i=R_i-R_{i+1}` とすれば、更新後の行列には
:math:`H_{i+1}s_i=y_i` を要求できる。この条件を満たすランク1の補正の一つは

.. math::
   :label: scf-broyden-step

   H_{i+1}=H_i+\frac{(y_i-H_i s_i)s_i^{\mathsf T}}{s_i^{\mathsf T}s_i} .

この補正を加えると、更新後の行列は、直前の密度変化から二つの反復の残差の差を再現する。電子状態計算向けにはJohnsonの改良法 [ScfJohnson]_ もある。
計算事例で使うQuantum ESPRESSOは密度をBroyden型で混合し、``mixing_beta`` は混合の割合、``mixing_mode`` は組み合わせる遮蔽（前処理）の種類
（``'plain'``、``'TF'``、``'local-TF'``）を指定する [BasisQeInput]_。
OpenMXの ``scf.Mixing.Type`` に指定する ``RMM-DIISK`` は、波数空間で表した電子密度を、Kerker型の重みを付けたPulay型の方法（RMM-DIIS）で混合する方式である [ScfOpenmxMixing]_。

.. _scf-occupations:

フェルミ準位付近の占有の振動
----------------------------

金属では、二つの準位が反復のたびにフェルミ準位をまたぐと、電子の占有先が交代する。
このような入れ替わりは密度を不連続に変え、解の近くで写像を線形化する根拠を失わせる。
\ :ref:`スメアリング<smearing>`\ を使うと、準位が動いても占有数が連続的に変化する。
幅を広げると写像は滑らかになるが、計算する占有分布とエネルギーも変わる。

.. _scf-convergence-criteria:

エネルギーと力・応力の収束判定
------------------------------

自己無撞着な基底状態では、電子数を保つ密度変化に対してエネルギーが停留する [DftHohenberg1964]_ [DftKohnSham1965]_。
微分可能なエネルギー汎関数を固定構造・固定基底で展開すると、一次項は化学ポテンシャル :math:`\mu` と
電子数変化の積 :math:`\mu\int e_i\,d\boldsymbol r=0` になる。二次変分を :math:`A` とすれば

.. math::
   :label: scf-stationary-error

   E[n_*+e_i]-E[n_*]=\tfrac12\langle e_i,A e_i\rangle+O(\|e_i\|^3).

入力密度から一度だけ軌道を解いて評価するHarris–Foulkesエネルギーも、自己無撞着点近傍で一次の誤差が消える
[ScfHarris]_ [ScfFoulkes]_。ただし、連続する2回のエネルギー差は、真の解とのエネルギー差とは異なる。
Quantum ESPRESSOの ``conv_thr`` はSCFによるエネルギー誤差の推定値に対する閾値（セル全体、Ry）である [BasisQeInput]_。

一方、イオン座標を :math:`X` とすると、イオンに働くHellmann–Feynman力には :math:`-\int n\,\partial v_{\rm ext}/\partial X\,d\boldsymbol r` が入る。
密度を :math:`e_i` だけ誤ったとき、この項の誤差は :math:`e_i` の一次である。
ひずみに関する微分から求める応力にも、一般に一次の誤差が残る。
密度誤差を1桁減らすと、エネルギー誤差は約2桁減るが、力の誤差は約1桁しか減らない。
そのため、エネルギー誤差の推定値（``conv_thr`` など）で止めた計算では、力や応力がまだ収束していないことがある。構造緩和では同じ構造のままSCF閾値を厳しくし、
力や応力の差が、緩和で判定したい力や応力より小さくなったかを調べる。

.. _scf-initial-guess:

初期密度と複数の自己無撞着解
----------------------------

孤立原子の密度の重ね合わせは初期値の一例である。電子数が等しくても、初期のスピン配置が異なれば
別の不動点に達しうる。\ :ref:`スピン非制限計算<spin_restriction>`\ や\ :ref:`Hubbard模型の平均場<hubbard-mean-field>`\ では、
残差が小さいことだけから最低エネルギーの解かどうかを決められない。

:ref:`Born–Oppenheimer分子動力学（BOMD）<ab-initio-md>`\ では、直前のイオン配置で求めた密度や軌道を次の初期値に使える。
ただし直前の密度をそのまま初期値に使うと時間反転対称性が崩れ、SCF誤差が力に残ると全エネルギーが系統的にずれうる。
拡張ラグランジアンBOMD [ScfNiklasson]_ は、密度の補助自由度を時間反転対称に時間発展させて初期値を作る。

.. _scf-guess-localized:

Gauss基底などの局在基底でSCFの初期密度と軌道を作る
--------------------------------------------------

Gauss基底で分子のSCFを始めるには、最初の占有軌道を選ぶか、最初のFock行列を作れる密度を与える。
同じ電子数から出発しても、反復回数だけでなく、収束する電子状態も変わりうる。

.. _scf-guess-core:

コアハミルトニアンから占有軌道を選ぶ（CORE）
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

電子の運動エネルギーと核からの引力を合わせた一電子行列を :math:`H_0`、基底の重なり行列を :math:`S` とする。
**コアハミルトニアン初期推定** では、:math:`H_0` と重なり行列 :math:`S` を含む一般化固有値問題を解く。線形独立な実基底で、軌道係数を列に並べた行列を :math:`C`、
軌道エネルギーの対角行列を :math:`\Lambda` とすると、

.. math::
   :label: scf-guess-projector

   H_0 C=SC\Lambda,\qquad C^\mathsf{T}SC=I,\qquad
   P^\sigma=C^\sigma_{\rm occ}(C^\sigma_{\rm occ})^\mathsf{T} .

:math:`C^\sigma_{\rm occ}` は、両スピンに共通の :math:`C` からスピン :math:`\sigma` の電子数だけエネルギーの低い列を取った行列である。
この節では各スピンの密度行列を :math:`P^\sigma` と書く。コア推定には他の電子による核の遮蔽が入らないため、
多電子系では軌道が核の近くに偏り、自己無撞着解とは異なる順序で軌道を占めることがある [ScfLehtola2019]_。

.. _scf-guess-atomic:

原子の密度を足すSADと、ポテンシャルを足すSAP
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**原子密度の重ね合わせ** （superposition of atomic densities, SAD）は、孤立原子の密度行列を分子基底の対応する位置に置き、足し合わせる。
単一の行列式の密度は式\ :eq:`scf-guess-projector`\ より :math:`P^\sigma S P^\sigma=P^\sigma` を満たす。
原子を別々に解いて足したSAD密度は一般にはこの冪等性をもたないが、電子間相互作用を含む最初のFock行列は作れる [ScfLehtola2019]_。
それを対角化し、占有軌道から次の密度を組み立てる。

平面波・実空間計算でも原子の電荷密度を足して初期密度を作れる。例えば\ `Quantum ESPRESSO 7.5 <https://www.quantum-espresso.org/Doc/INPUT_PW.html>`__\ の新規SCFでは、
初期ポテンシャルを原子密度から作る ``startingpot='atomic'`` と、初期波動関数を原子軌道と乱数成分から作る ``startingwfc='atomic+random'`` が既定である。

**原子ポテンシャルの重ね合わせ** （SAP）では、遮蔽を含む原子の有効ポテンシャルを足し、運動エネルギーを加えた一電子行列から軌道を作る。
Hückel型は原子軌道のエネルギーと重なりから一電子行列を組み立てる。一般化Wolfsberg–Helmholz（GWH）近似では非対角要素を、
対角エネルギーの平均と軌道の重なりに比例させる [ScfLehtola2019]_。

既知の占有空間があれば、小さな基底での解を大きな基底に射影し、直交化して初期軌道にできる。
近い構造で保存した軌道を読み込むのも同じ発想である。隣り合う配置から初期値を取るBOMDでの注意点は\ :ref:`scf-initial-guess`\ にある。

* `Psi4 1.10.xのSCFマニュアル <https://psicode.org/psi4manual/1.10.x/scf.html#initial-guess>`__\ では、複数原子の系の既定は ``SAD``、単原子の既定は ``CORE`` である。
  ``HUCKEL``、``GWH``、``SAP``、保存軌道を読む ``READ`` なども指定できる。
* `PySCFの分子SCF <https://pyscf.org/user/scf.html#initial-guess>`__\ の既定 ``init_guess='minao'`` は、最小基底の原子軌道を計算基底へ射影して原子密度を組み立てるSADの一種である。
  ``'atom'``、コア推定の ``'1e'``、``'huckel'``、保存軌道を読む ``'chk'`` なども選べる。

.. _scf-guess-symmetry-breaking:

RHFからスピン対称性を破った初期軌道へ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

閉殻のコア推定とスピン平均したSADは、ともに :math:`P^\alpha=P^\beta` を与える。この密度を\ :ref:`非制限の方程式<spin_restriction>`\ に渡しても、
式\ :eq:`sr-fock-alpha`\ の二つのFock行列は一致し、同じ占有の選び方で反復する限り両スピンの密度は等しいままである。
別のスピン状態を探索するには、例えばサイトごとに符号が交替する場を両スピンに逆向きに加えて初期軌道を作り、場を外してSCFを行う。
Psi4 1.10.xの ``GUESS_MIX`` （既定はfalse）は、空間対称性を :math:`C_1` としたUHF・UKSで初期の最高占有軌道と最低空軌道を混ぜる。

制限解がスピンを分極させる微小な軌道変化に対しても極小かどうかは、\ :ref:`安定性解析<spin-stability>`\ で調べる。例えば\ :secref:`開放端のHubbard鎖<hubbard-example>`\ では、反発が鎖長ごとのしきい値を超えると、交替する微小なスピン偏りが増幅し、制限解は非制限の空間で極小でなくなる。
`Psi4のSTABILITY_ANALYSIS <https://psicode.org/psi4manual/1.10.x/scf.html#stability-analysis>`__\ では ``CHECK`` が軌道ヘシアンの固有値を調べ、UHFの ``FOLLOW`` は不安定な方向に軌道を回してSCFを再開する。
`PySCFの安定性解析 <https://pyscf.org/user/scf.html#stability-analysis>`__\ では、軌道の制約を保つ変化に対する不安定性と、制約を緩めたときの不安定性を調べられる。

.. _scf-guess-example:

PPP型の開放鎖で初期の電荷分布を比べる
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

核の遮蔽を省くと電荷はどこに偏るだろうか。等間隔の開いた鎖の各サイトに陽子1個と直交軌道1個を置き、偶数 :math:`N` サイトに両スピンの電子を :math:`N/2` 個ずつ入れる。
Pariser–Parr–Pople（PPP）型の模型で、電子間反発をサイト番号 :math:`i,j=0,\ldots,N-1` の差で決まるOhno型とする。
最近接ホッピングの大きさ :math:`t>0` をエネルギーの単位に選ぶと、一電子行列と反発は

.. math::
   :label: scf-guess-chain-core

   \gamma_{ij}=\frac{4t}{\sqrt{1+4(i-j)^2}},\qquad
   (H_0)_{ii}=-\sum_{j\ne i}\gamma_{ij},\qquad (H_0)_{i,i\pm1}=-t

となる。他の行列要素はゼロで、同じサイトの陽子による引力は全サイトに共通なのでエネルギーの原点に含めた。
鎖の中央では両側の陽子が近く、端よりも :math:`(H_0)_{ii}` が低い。コア推定はこの引力だけをホッピングと合わせて占有軌道を選ぶため、中央に電子が集まる。

反復で使う各スピンのFock行列 :math:`H^\sigma` には、電子間反発によるHartree項と同じスピンの交換項が加わる。
サイト :math:`k` の両スピンを合わせた電子数を :math:`n_k=P^\alpha_{kk}+P^\beta_{kk}` とすると、

.. math::
   :label: scf-guess-chain-fock

   H^\sigma_{ij}=(H_0)_{ij}+\delta_{ij}\sum_k\gamma_{ik} n_k-\gamma_{ij}P^\sigma_{ij} .

SADに対応する原子密度では、各スピンの対角要素を1/2、非対角要素をゼロとする。全サイトで :math:`n_k=1` なので、
各サイトの陽子がほかのサイトに及ぼす引力は、その陽子の位置に置いた電子のHartree項と打ち消し合う。ただし最初のFock行列のホッピングからできる占有軌道は隣接サイトに広がり、密度行列には非対角要素が生じる。
これが次の交換項を変えるため、原子密度からも反復が要る。

:numref:`fig-scf-guess-chain`\ 左の16サイト鎖では、コア推定で中央の1サイトに1.413個の電子が載る。初めて電子間反発を入れて対角化すると、
同じサイトの出力は0.338個まで下がる。これを入力に35 %混ぜると、次の入力は1.037個となる。図の右では両方の推定に同じ線形混合（式\ :eq:`scf-simple`、:math:`\alpha=0.35`）を使った。
両スピンの密度行列の全要素で出力と入力の差の最大絶対値が :math:`10^{-9}` 未満になったときに止めると、
16サイトではコア推定から103回、原子密度から99回の更新で同じ制限解に着いた。

.. figure:: images/scf-guess-chain.svg
   :name: fig-scf-guess-chain
   :width: 680px
   :alt: 左ではコア推定の電子が両端から中央へ偏り、原子密度は各サイト1個。右では両系列とも鎖が長くなると更新回数が増える。

   左は16サイトの初期電子数（両スピンの和）、右は各鎖長で制限解に達するまでの密度行列の更新回数。どちらも丸がコア推定、正方形が原子密度である。

制限解の安定性を調べるため、スピンごとの軌道を変えて全エネルギーを評価する。電子のエネルギーに異なるサイトの陽子間反発を加えると、

.. math::
   :label: scf-guess-chain-energy

   E=\tfrac12\sum_{\sigma}\mathrm{Tr}\!\left[(H_0+H^\sigma)P^\sigma\right]
       +\sum_{i<j}\gamma_{ij} .

最初の項では :math:`H^\sigma` を評価する密度と :math:`P^\sigma` をそろえ、電子間相互作用を1組につき1回数える。
この16サイトの制限解は、非制限の空間では不安定である。収束したFock行列の対角に交互の場 :math:`(-1)^i\,0.0005t` を両スピンで逆符号に加えて初期軌道を作ると、
その軌道を場なしのエネルギー式で評価した時点で、制限解よりエネルギーが低い。その軌道から反復すると、スピン密度の符号が交替する解に着く。陽子間反発を含む1サイトあたりのエネルギーは、
制限解の :math:`-0.62888t` から :math:`-0.67501t` に下がった。解の近くで反復の速さを決めるのは、式\ :eq:`scf-condition`\ で見た誤差の縮小率である。エネルギーの安定性は軌道変化に対して判定する。

`水素鎖のRKS-PBE計算 <https://example.quloud-platform.quemix.com/hydrogen_chain/reproduction.html#hchain-reproduction-rks-pbe>`__\ では、長い鎖でコア推定が反復上限に達し、SADで解が得られた。
1サイト1軌道の模型では、核近くでの軌道の広がりは固定されている。模型で確かめたのは、遮蔽を省いた初期密度から最初の対角化で大きなサイト間の電荷移動が起きることである。\ `水素鎖の非制限計算 <https://example.quloud-platform.quemix.com/hydrogen_chain/reproduction.html#hchain-reproduction-unrestricted>`__\ でも、スピン状態の探索には初期軌道に交互の場を使っている。
次の周期セルの例では、初期密度の誤差を波長ごとに分け、混合法によって各成分の減り方がどう変わるかを調べる。


.. _scf-example:

説明用の事例：周期セルの密度応答
--------------------------------

長波長成分の働きだけを取り出すため、1方向に並ぶ密度の余弦成分を使う。長さとエネルギーを模型単位で測り、
:math:`m=1,\ldots,L/2`、:math:`G_m=2\pi m/L` とする。各成分の振幅 :math:`x_m` に強さ :math:`h` の
外場が :math:`b_m=1/m` の重みで結合する。次のエネルギーの停留条件を残差ゼロの方程式として解く。

.. math::
   :label: scf-example-model

   \begin{aligned}
   E(x,h)&=\tfrac12\sum_m D_m x_m^2-h\sum_m b_m x_m,\\
   R_m&=h b_m-D_m x_m,\qquad x_{*,m}=h b_m/D_m .
   \end{aligned}

金属型は :math:`D_m=1+1/G_m^2`、絶縁体型は :math:`D_m=1+1/(1+G_m^2)` とした。
この模型はバンドを解かず、金属と絶縁体の長波長応答を直接与える。
:math:`h=1`、初期密度 :math:`x=0`、:math:`\alpha=0.4` とし、
:math:`\|R_i\|_2/\|R_0\|_2<10^{-8}` に初めて達する更新回数を数えた。
Kerkerは :math:`q_0=1`、DIISは直近6組までの残差、Broydenは :math:`H_0=I/\alpha` を使った。
金属型の :math:`D_m` は :math:`k_{\rm TF}=1` の式\ :eq:`scf-metal-kernel`\ と同じ形なので、:math:`q_0=1` のKerkerでは
全成分が毎回 :math:`1-\alpha=0.6` 倍になり、更新回数は :math:`L` によらない。
この模型では、残差をエネルギーの負の勾配 :math:`-\partial E/\partial x_m` と同一視している。

表の線形混合の列では、セルを長くすると金属型だけが収束条件を外れる。

.. list-table:: セル長と応答の型を変えたときの更新回数
   :name: tab-scf-mixing-updates
   :header-rows: 1

   * - 応答
     - :math:`L`
     - 線形
     - Kerker
     - DIIS
     - Broyden
   * - 金属型
     - 8
     - 30
     - 37
     - 5
     - 8
   * - 金属型
     - 16
     - 発散
     - 37
     - 12
     - 14
   * - 金属型
     - 32
     - 発散
     - 37
     - 22
     - 17
   * - 絶縁体型
     - 8
     - 30
     - 65
     - 5
     - 8
   * - 絶縁体型
     - 16
     - 29
     - 174
     - 9
     - 13
   * - 絶縁体型
     - 32
     - 28
     - 615
     - 12
     - 14

金属型の :math:`L=16` では :math:`D_1=7.48` で、線形混合は最長波長の誤差を毎回約 :math:`-1.99` 倍する。
\ :numref:`fig-scf-mixing-errors`\ の左で、この系列だけが右上がりになる。
一方、絶縁体型では長波長を抑えすぎると収束が遅れる。表では同じKerker因子を使うと
:math:`L=32` の絶縁体型に615回を要する。

.. figure:: images/scf_mixing_errors.svg
   :name: fig-scf-mixing-errors
   :width: 680px
   :alt: 金属型で線形混合の残差が増大し、他の3法では減衰する。密度誤差の方向を固定すると共役な力とエネルギーの誤差は異なる傾きを示す。

   左は金属型（:math:`L=16`）で4法により密度を更新したときの相対残差（水平線は停止閾値）。右は密度を解から一定方向にずらしたときのエネルギーと共役な力の絶対誤差。

外場に共役な力は :math:`-\partial E/\partial h=\sum_m b_m x_m` である。右図では、同じ金属型の系で
:math:`x=(1+t)x_*` と置き、:math:`t` を1から :math:`10^{-6}` まで変えた。相対残差は :math:`|t|`、
エネルギー誤差は :math:`t^2\sum_m D_m x_{*,m}^2/2`、力の絶対誤差は :math:`|t\sum_m b_m x_{*,m}|` となる。
両対数で測った傾きはそれぞれ2と1である。

.. _scf-limits:

解釈と限界
----------

この小さな模型は1方向の線形応答を指定している。実際の3次元結晶の反復回数や最適な混合割合は、
密度の非線形な応答、構造、占有、基底、初期値、前処理によって変わる。極端に近づいた原子や縮退した占有、
競合する磁気解が原因のときは、混合割合を小さくするだけでは解決しない。

SCFの残差が小さいとは、選んだ計算条件で密度が自己無撞着になったという意味である。
\ :ref:`k点サンプリング<kpoint_sampling>`、\ :ref:`基底の打ち切り<basis-set-cutoff>`、スメアリング幅を変えたときの
物性値の収束には、それぞれ独立の検討が要る。ハイブリッド汎関数での交換の扱いや、共役勾配法などによる
軌道の直接最小化では、反復の対象や誤差の測り方も変わる。

.. _scf-related:

関連資料
--------

* :ref:`structure-optimization`
* `CuとSiのk点収束 <https://example.quloud-platform.quemix.com/kpoints/kpoint_convergence.html>`_ と
  `計算条件と圧力のばらつき <https://example.quloud-platform.quemix.com/kpoints/reproduction.html>`_
* `Cuの格子定数 <https://example.quloud-platform.quemix.com/cu_lattice/lattice_constant.html>`_

.. _scf-references:

参考文献
--------

* DFTK developers, `Self-consistent field methods <https://docs.dftk.org/stable/guide/self_consistent_field/>`_.

.. [ScfKerker] G. P. Kerker, “Efficient iteration scheme for self-consistent pseudopotential calculations,”
   *Phys. Rev. B* **23**, 3082–3084 (1981), `doi:10.1103/PhysRevB.23.3082 <https://doi.org/10.1103/PhysRevB.23.3082>`__.
.. [ScfPulay] P. Pulay, “Convergence acceleration of iterative sequences. The case of SCF iteration,”
   *Chem. Phys. Lett.* **73**, 393–398 (1980), `doi:10.1016/0009-2614(80)80396-4 <https://doi.org/10.1016/0009-2614(80)80396-4>`__.
.. [ScfAnderson] D. G. Anderson, “Iterative procedures for nonlinear integral equations,”
   *J. ACM* **12**, 547–560 (1965), `doi:10.1145/321296.321305 <https://doi.org/10.1145/321296.321305>`__.
.. [ScfBroyden] C. G. Broyden, “A class of methods for solving nonlinear simultaneous equations,”
   *Math. Comp.* **19**, 577–593 (1965), `doi:10.1090/S0025-5718-1965-0198670-6 <https://doi.org/10.1090/S0025-5718-1965-0198670-6>`__.
.. [ScfJohnson] D. D. Johnson, “Modified Broyden's method for accelerating convergence in self-consistent calculations,”
   *Phys. Rev. B* **38**, 12807–12813 (1988), `doi:10.1103/PhysRevB.38.12807 <https://doi.org/10.1103/PhysRevB.38.12807>`__.
.. [ScfHarris] J. Harris, “Simplified method for calculating the energy of weakly interacting fragments,”
   *Phys. Rev. B* **31**, 1770–1779 (1985), `doi:10.1103/PhysRevB.31.1770 <https://doi.org/10.1103/PhysRevB.31.1770>`__.
.. [ScfFoulkes] W. M. C. Foulkes and R. Haydock, “Tight-binding models and density-functional theory,”
   *Phys. Rev. B* **39**, 12520–12536 (1989), `doi:10.1103/PhysRevB.39.12520 <https://doi.org/10.1103/PhysRevB.39.12520>`__.
.. [ScfNiklasson] A. M. N. Niklasson, “Extended Born–Oppenheimer molecular dynamics,”
   *Phys. Rev. Lett.* **100**, 123004 (2008), `doi:10.1103/PhysRevLett.100.123004 <https://doi.org/10.1103/PhysRevLett.100.123004>`__.
.. [ScfOpenmxMixing] OpenMX developers, “SCF convergence basics,” *OpenMX Ver. 4.0 User's Manual*, Sec. 16.1,
   `https://openmx-square.org/openmx_man4.0/s16_1_scf-convergence-overview.html <https://openmx-square.org/openmx_man4.0/s16_1_scf-convergence-overview.html>`__.

.. [ScfLehtola2019] S. Lehtola, “Assessment of Initial Guesses for Self-Consistent Field Calculations. Superposition of Atomic Potentials: Simple yet Efficient,”
   *J. Chem. Theory Comput.* **15**, 1593–1604 (2019), `doi:10.1021/acs.jctc.8b01089 <https://doi.org/10.1021/acs.jctc.8b01089>`__.
