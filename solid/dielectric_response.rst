.. _dielectric-response:

誘電率と極性格子振動
====================

絶縁体に弱い電場をかけると、電子の分布が変わり、正負のイオンの位置も互いにずれる。
ゆっくり変わる電場には両方が追随できる。イオンの振動より速く向きが変わる電場には、主に電子が応答する。
この二つの周波数域で測る誘電率の違いを、一つの極性格子振動が電場から受ける力から求めよう。

**前提知識**: :ref:`周期結晶の分極<periodic-polarization>`、:ref:`Born有効電荷<fo-born-charge>`、:ref:`強誘電不安定性の起源<ferroelectric-origin>`、
:ref:`LO–TO分裂<lo-to-splitting>`、:ref:`極性ソフトモード<polar-soft-mode>`、:ref:`Landau理論の電場応答<landau-curie-weiss>`。

**学習目標**:

* 電気感受率と比誘電率を定義し、イオンを固定した値と緩和した値を区別する。
* 極性モードの電荷と復元力から誘電関数を求め、その極と零点からLyddane–Sachs–Tellerの関係を導く。
* モードの軟化が静的な誘電率に与える寄与と、その逆数の温度依存を説明する。

.. _dielectric-constant:

巨視的な電場、分極、比誘電率
----------------------------

物質内部で単位胞より大きな領域にわたり平均した電場を :math:`\boldsymbol E` とする。
試料表面の分極電荷が作る反電場もこの内部電場に加わるので、外から印加した電場とは一般に値が異なる。
ここではセルの形と体積を固定し、平衡状態からの微小な変化をSI単位で表す。分極を :math:`\boldsymbol P`、
電束密度を :math:`\boldsymbol D`、真空の誘電率を :math:`\varepsilon_0` とすると

.. math::
   :label: der-susceptibility

   \begin{aligned}
   \Delta P_\alpha&=\varepsilon_0\sum_\beta\chi_{\alpha\beta}E_\beta,\\
   \Delta D_\alpha&=\varepsilon_0 E_\alpha+\Delta P_\alpha
   =\varepsilon_0\sum_\beta\varepsilon_{{\rm r},\alpha\beta}E_\beta,\\
   \varepsilon_{{\rm r},\alpha\beta}&=\delta_{\alpha\beta}+\chi_{\alpha\beta}.
   \end{aligned}

:math:`\chi_{\alpha\beta}` は :math:`\beta` 方向の電場に対する :math:`\alpha` 方向の分極の応答で、無次元の **電気感受率** である。
:math:`\delta_{\alpha\beta}` は単位行列の成分、:math:`\varepsilon_{\rm r}` は無次元の **比誘電率** である。
自発分極をもつ相では、:math:`\Delta P` はその自発分極から測る。以下では、等方的な結晶または応答が他方向と混ざらない
主軸に沿う場合に :math:`\varepsilon_{\rm r}` の添字を省き、比誘電率を :math:`\varepsilon` と書く。

.. _electronic-ionic-dielectric:

電子だけが追随する周波数と静的な誘電率
--------------------------------------

赤外域の極性光学振動より十分高く、可視・紫外などに現れる最初の電子吸収より十分低い周波数帯を考える。
この帯域があれば、電子は電場に追随する一方、イオンの変位は電場の周期についていけない。
このときの比誘電率を :math:`\varepsilon(\infty)` と書く。記号の :math:`\infty` は格子の振動数を基準にした高周波を指す。

一方、静電場をかけ続ければ、イオンは電場の力と復元力が釣り合う位置へ移る。その位置での応答を
静的な比誘電率 :math:`\varepsilon(0)` とする。セルを固定し、同じ絶縁相の内部で応答をとれば

.. math::
   :label: der-static-split

   \varepsilon(0)=\varepsilon(\infty)+\Delta\varepsilon_{\rm ion}

である。電子がイオンの変位に伴って再配置される効果は、格子の寄与 :math:`\Delta\varepsilon_{\rm ion}` を決める有効電荷に含まれる。

.. _polar-mode-dielectric:

極性モードの有効電荷と誘電関数
------------------------------

まず二つのイオンが逆向きに動く光学振動を考える。正の有効電荷をもつイオンの変位から負のイオンの変位を引いた相対変位を
:math:`x` とする。電荷の大きさを :math:`Z^*e`、単位胞の体積を :math:`\Omega` とすれば、1胞の双極子の変化は
:math:`Z^* e x`、格子分極は :math:`P_{\rm ion}=Z^* e x/\Omega` となる。
電場との相互作用エネルギー :math:`-Z^* e x E` を :math:`x` で微分し、符号を変えると電場の力が得られる。
換算質量 :math:`\mu` と、巨視的な電場がないときの角振動数 :math:`\omega_{\rm TO}` を使えば

.. math::
   :label: der-driven-oscillator

   \mu\ddot x+\mu\omega_{\rm TO}^2x=Z^*e E,\qquad
   x(\omega)=\frac{Z^*e}{\mu(\omega_{\rm TO}^2-\omega^2)}E(\omega).

右式は :math:`e^{-i\omega t}` に比例する調和電場に対する定常成分である。減衰を省き、共鳴点の外で考えた。
変位にもう一度 :math:`Z^*e/\Omega` を掛けると分極が得られる。
式\ :eq:`der-susceptibility`\ を使って電子の応答と足し合わせると

.. math::
   :label: der-scalar-response

   \varepsilon(\omega)=\varepsilon(\infty)+\frac{S}{\omega_{\rm TO}^2-\omega^2},
   \qquad S=\frac{(Z^*e)^2}{\varepsilon_0\Omega\mu} .

:math:`S` は電場がこのモードを励起する強さ（振動子強度）で、単位は :math:`{\rm s}^{-2}` である。
静的な比誘電率への格子の寄与は :math:`\Delta\varepsilon_{\rm ion}=S/\omega_{\rm TO}^2`、その分極は :math:`P_{\rm ion}=\varepsilon_0\Delta\varepsilon_{\rm ion}E` である。同じ電荷なら復元力が弱いほど大きく動く。

多原子の結晶では、Γ点の各モードの変位パターンに沿って電荷を足す。
質量重み付き動的行列の規格化した実固有ベクトルの成分を :math:`e_{\kappa\beta,m}` とする。
これはモード :math:`m` の原子 :math:`\kappa`、方向 :math:`\beta` の成分である。質量を :math:`M_\kappa`、
質量重み付き基準座標を :math:`Q_m` とすると、実変位と質量重み付きのモード電荷 :math:`z_{m\alpha}` は

.. math::
   :label: der-mode-charge

   \begin{aligned}
   u_{\kappa\beta}&=\sum_m\frac{e_{\kappa\beta,m}}{\sqrt{M_\kappa}}Q_m,\\
   z_{m\alpha}&=e\sum_{\kappa\beta}
   Z^*_{\kappa,\alpha\beta}\frac{e_{\kappa\beta,m}}{\sqrt{M_\kappa}} .
   \end{aligned}

:math:`Z^*_{\kappa,\alpha\beta}` の添字の順は\ :ref:`Born有効電荷<fo-born-charge>`\ に合わせた。
この規格化で :math:`Q_m` の単位は :math:`{\rm kg}^{1/2}{\rm m}`、:math:`z_{m\alpha}` の単位は :math:`{\rm C}\,{\rm kg}^{-1/2}` である。
文献で「モードの有効電荷」と呼ぶ量は、Born有効電荷を変位パターンで射影し、変位ベクトルのノルムで割った無次元の数で、
ここでの :math:`z_{m\alpha}` とは規格化が異なる [DerGonzeLee]_。
調和近似ではモードごとの復元力が独立なので、:math:`\ddot Q_m+\omega_m^2 Q_m=\sum_\beta z_{m\beta}E_\beta` を解き、
格子分極 :math:`\sum_m z_{m\alpha}Q_m/\Omega` を求めればよい [DerGonzeLee]_ [Baroni2001]_。

.. math::
   :label: der-mode-sum

   \begin{aligned}
   S_{m,\alpha\beta}&=\frac{z_{m\alpha}z_{m\beta}}{\varepsilon_0\Omega},\\
   \varepsilon_{\alpha\beta}(\omega)&=\varepsilon_{\alpha\beta}(\infty)
   +\sum_{m}\frac{S_{m,\alpha\beta}}{\omega_m^2-\omega^2}.
   \end{aligned}

和は安定な絶縁体のΓ点の光学モード（巨視的な電場をゼロにした力定数）について取る。剛体並進のモードは電荷中性により
分極を変えない。光学モードでも各原子からの寄与が打ち消し合って :math:`z_m=0` なら、このモードは誘電率に寄与しない。

.. _lst-derivation:

誘電関数の極・零点とLyddane–Sachs–Tellerの関係
-----------------------------------------------

長波長の静電極限では、横波の格子振動の分極は波数に垂直で、縦方向の分極電荷を生まない。
電場で駆動したとき、横波の固有角振動数 :math:`\omega_{\rm TO}` は式\ :eq:`der-scalar-response`\ の分母がゼロになる **極** として現れる。
これに対して電荷を外部から与えずに縦波を立てると、Gaussの法則 :math:`\boldsymbol q\cdot\boldsymbol D=0` により、
縦成分は :math:`D_\parallel=0` となる。縦電場がゼロでなければ、:math:`D_\parallel=\varepsilon_0\varepsilon(\omega)E_\parallel` を
満たすには :math:`\varepsilon(\omega)=0` が必要である。これが縦波の固有角振動数 :math:`\omega_{\rm LO}` を決める **零点** である。

一つの極性モードでは、零点の条件を解き、その結果を静的な応答と組み合わせると

.. math::
   :label: der-longitudinal-zero

   \begin{aligned}
   \omega_{\rm LO}^2&=\omega_{\rm TO}^2+S/\varepsilon(\infty),\\
   \varepsilon(0)&=\varepsilon(\infty)+S/\omega_{\rm TO}^2 .
   \end{aligned}

両式から :math:`S` を消去すると、Lyddane–Sachs–Teller（LST）の関係、式\ :eq:`sm-lst`\ を得る [LST1941]_。
縦波は自分の作る電場からも復元力を受ける。これが\ :ref:`LO–TO分裂<lo-to-splitting>`\ と、静的な誘電率が電子だけの値を上回ることとを結んでいる。

同じ方向のスカラー応答に複数の極性モードが寄与する場合、式\ :eq:`der-mode-sum`\ を通分すると、分母はTOの極、
分子はLOの零点を根にもつ :math:`\omega^2` の多項式になる。高周波側の定数で規格化すると

.. math::
   :label: der-lst-product

   \frac{\varepsilon(\omega)}{\varepsilon(\infty)}
   =\prod_m\frac{\omega_{{\rm LO},m}^2-\omega^2}
                 {\omega_{{\rm TO},m}^2-\omega^2} .

:math:`\omega=0` を入れれば静的な比はLOの振動数の2乗の積とTOのそれとの比になる。
この形は、減衰がなく応答が一つのスカラーに分離できる場合の関係である。
異方性のある結晶では、波数の向き :math:`\hat{\boldsymbol q}` について :math:`\hat{\boldsymbol q}\cdot\varepsilon(\omega)\cdot\hat{\boldsymbol q}=0` の根がその向きのLO振動数を与える。
テンソルの個々の成分の零点をそのままLO振動数に割り当てることはできない。

.. _dielectric-soft-mode:

ソフトモードと静的な誘電率の温度依存
------------------------------------

:ref:`極性ソフトモード<polar-soft-mode>`\ が一つあり、その振動子強度 :math:`S` と他のモード・電子による背景
:math:`\varepsilon_{\rm b}` が温度でほぼ変わらないとする。常誘電相で
:math:`\omega_{\rm TO}^2=a_{\rm TO}(T-T_0)` と書ける温度域を考える [Cochran1960]_。:math:`a_{\rm TO}` は二乗角振動数の温度勾配である。静的な応答は

.. math::
   :label: der-soft-inverse

   \varepsilon(0)=\varepsilon_{\rm b}+\frac{C}{T-T_0},\qquad C=\frac{S}{a_{\rm TO}} .

となる。温度を下げて復元力が弱まるにつれ、同じ電場で大きな分極が生じる。
背景を引いたモードの感受率は\ :ref:`Curie–Weissの法則<paraelectric-phase>`\ に従う。
\ :ref:`Landau理論<landau-curie-weiss>`\ の分極の二次係数を :math:`a_{\rm L}(T-T_0)` と書けば、
式\ :eq:`fe-curie-constant`\ の :math:`1/(\varepsilon_0 a_{\rm L})` がこのモードの :math:`S/a_{\rm TO}` に対応する。
:math:`T_0` は二乗振動数を外挿してゼロになる温度であり、一次転移ではその前に相が変わる。
またSrTiO\ :sub:`3`\ の量子常誘電状態（\ :secref:`ソフトモードの記事のSrTiO₃の節<sm-octahedral-rotation>`\ ）では、低温で誘電率の増大が飽和する [MullerBurkard1979]_。

.. _local-field-clausius-mossotti:

局所電場とClausius–Mossottiの関係
---------------------------------

モードの変位を使わず、一つ一つの双極子の分極率から結晶の誘電率を組み立てる見方もある。
前節のBorn有効電荷と巨視的な電場による記述では、局所場の効果はすでに :math:`Z^*` と :math:`\omega_{\rm TO}` に含まれている。
ここで述べる補正は別の見方であり、前節の式にさらに掛けてはならない。
出発点は試料の反電場を含む内部の平均電場である。個々の双極子が感じる **局所電場** を求めるには、その位置で周囲の双極子が作る場を考える。等方的に分極する媒質に球形の空洞を考え、
空洞内に戻した近接双極子の場の和が立方対称性により打ち消し合うLorentz模型では

.. math::
   :label: der-lorentz-field

   E_{\rm loc}=E+\frac{P}{3\varepsilon_0},\qquad
   p=\alpha_{\rm p} E_{\rm loc},\qquad P=N_{\rm v}p .

:math:`N_{\rm v}` は同種の分極単位の数密度、:math:`\alpha_{\rm p}` は1単位のSI分極率である。引数の電場を内部の平均電場 :math:`E` と
局所電場 :math:`E_{\rm loc}` とで取り違えると、隣の双極子による増幅を落としてしまう。
上式に :math:`P=\varepsilon_0(\varepsilon-1)E` を入れ、:math:`x=N_{\rm v}\alpha_{\rm p}/(3\varepsilon_0)` とおくと

.. math::
   :label: der-clausius-mossotti

   (\varepsilon-1)(1-x)=3x,\qquad
   \frac{\varepsilon-1}{\varepsilon+2}=x .

これがClausius–Mossottiの関係である。:math:`x` が下から1に近づくと、局所電場が隣の分極を強める効果で
誘電率が発散する。これを「分極の破局」という。強誘電不安定性の古典的な見方の一つで、実際の多原子結晶では
近接原子間の力や結合の方向性も効く。立方対称でないサイトでは局所場の係数が1/3からずれる（\ :secref:`強誘電不安定性の起源<ferroelectric-instability-origin>`、[Slater1950]_）。

.. _dielectric-first-principles:

第一原理計算で電子の寄与と格子の寄与を分ける
--------------------------------------------

密度汎関数摂動論（DFPT）は、弱い電場や原子の変位に対する基底状態の一次応答を解く [DerGonzeLee]_ [Baroni2001]_。
イオンを固定した電場応答から :math:`\varepsilon(\infty)` を、電場と変位の混合二次微分からBorn有効電荷を、変位どうしの二次微分から力定数を得る。
LDA・GGAではバンドギャップの過小評価のため、:math:`\varepsilon(\infty)` が実験より大きく出やすい [DerLevineAllan]_。
質量重み付きの固有ベクトルで電荷を射影すれば、式\ :eq:`der-mode-sum`\ によりモードごとの寄与を特定できる。

有限電場法では、絶縁体に小さな電場をかけ、\ :ref:`Berry位相の分極<fo-berry-phase>`\ の変化を同じ枝で追う
[DerSouza]_ [DerUmari]_。イオンを固定して得た分極の傾きから電子の応答を求め、セルを固定して内部座標を緩和した場合の
傾きから静的な応答を求める。電場の符号を変えた二つの分極の差を使えば、参照構造がもつ自発分極は差で消える。

.. _dielectric-example:

説明用の事例：二原子鎖の極と零点
--------------------------------

正負のイオンが交互に並び、最近接同士が同じばね定数 :math:`k_s` で結ばれた一次元鎖を考える。
鎖が互いに平行に並んだ3次元の結晶とみなし、分極と電場は3次元の結晶中の量として扱い、各二原子胞に体積 :math:`\Omega` を割り当てる。
:math:`k_s` は、巨視的な電場以外の力（近くの双極子からの場を含む）をまとめた有効ばね定数とする。
振動の変位は鎖に沿う。長波長の波数を鎖と垂直に取れば横波で、この分極は巨視的な縦電場を作らない。
同じ変位に対して波数を鎖に平行に取れば縦波となり、縦電場の復元力が加わる。
Γ点では二つの最近接ばねの伸びの絶対値がどちらも :math:`|x|` になる。
1胞の弾性エネルギーは :math:`2(k_s x^2/2)` なので、巨視的な場をゼロとした光学振動の復元力の係数は :math:`2k_s` である。

.. math::
   :label: der-chain-parameters

   \mu=\frac{M_1 M_2}{M_1+M_2},\qquad \omega_{\rm TO}^2=\frac{2k_s}{\mu},
   \qquad S=\frac{(Z^*e)^2}{\varepsilon_0\Omega\mu} .

模型値として :math:`M_1=2\times10^{-26}` kg、:math:`M_2=3\times10^{-26}` kg、
:math:`k_s=12` N/m、:math:`\Omega=6\times10^{-29}` m³、電荷 :math:`\pm1.5e`、:math:`\varepsilon(\infty)=4` とした。
質量重み付きの2行2列の動的行列を対角化すると、一様な並進の振動子強度はゼロであり、光学モードだけが電場に応答する。
:math:`\omega_{\rm TO}=4.4721\times10^{13}` rad/s、:math:`S=9.0599\times10^{27}` s⁻² から
:math:`\varepsilon(0)=8.52994` を得た。

.. figure:: images/dielectric_chain_response.svg
   :name: fig-der-chain-response
   :width: 680px
   :alt: 誘電関数はTO振動数で極をもち、その高周波側でゼロを横切る。背景を引いた格子寄与の逆数は温度に対して直線になり、全比誘電率の逆数は下に曲がる。

   左は減衰のない誘電関数で、縦破線はTO、丸印はLO、横点線は電子の背景を表す。右の破線は格子寄与の逆数で、201〜400 Kの全域で直線となる。実線は電子の背景を含む全比誘電率の逆数。

:numref:`fig-der-chain-response`\ の左で極の高周波側をたどると、誘電関数は負の値からゼロを横切る。式\ :eq:`der-scalar-response`\ の符号が変わる区間を
二分して求めた零点は :math:`\omega_{\rm LO}=6.5307\times10^{13}` rad/s だった。
静的な比 :math:`\varepsilon(0)/\varepsilon(\infty)` と、独立に求めた :math:`(\omega_{\rm LO}/\omega_{\rm TO})^2` は、
どちらも2.132484となる。

図の右では、この鎖の振動子強度と電子の背景を保ち、ばねの復元力だけが温度で変わる模型にした。
:math:`a_{\rm TO}=10^{25}\,{\rm s}^{-2}{\rm K}^{-1}`、:math:`T_0=200` K と置くと、式\ :eq:`der-soft-inverse`\ から
:math:`C=906.0` K となる。:math:`T=210` K では格子の寄与が90.60で背景の4より大きい。
:math:`T=400` K では格子の寄与は4.53となり、背景と同程度である。
:math:`1/[\varepsilon(0)-\varepsilon(\infty)]` は直線だが、全比誘電率の逆数は :math:`T_0` の近くでだけその直線に近づく。

.. _dielectric-limits:

解釈と限界
----------

安定な参照構造で0 Kの調和力定数を用いた第一原理計算は、固定セル・単一分域の微小電場に対する応答を与える。
極の近くの吸収と線幅には減衰が、転移に近い温度での振動数の変化には非調和性が効く。
虚数振動数のモードをもつ構造は調和的に不安定であり、その値を静的な格子寄与の式へ入れても安定相の誘電率にはならない。

分極が逆向きの二つの分域があると、正向きの体積分率 :math:`f_+` が決める平均分極は :math:`(2f_+-1)P_{\rm s}` になる。
電場で\ :ref:`分域壁<ferroelectric-domains>`\ が動いて :math:`f_+` が変われば、各分域の自発分極の大きさ :math:`P_{\rm s}` が一定でも、測定される分極に変化が現れる。
したがって壁が追随できる周波数域では、単一分域の計算と異なる誘電応答を観測しうる。微小な電場でも分域壁はわずかに動き、
セラミックスでは室温の誘電率・圧電率のかなりの部分を占めうる [DerDamjanovic]_。電場による分域の成長そのものの観測例はMerz [Merz1954]_ にある。
単結晶と多結晶セラミックスでは結晶軸の配向や分域壁の動きやすさが異なる。計算値と測定値を比べるには、
測定の周波数、温度、試料の配向と分域、ひずみを固定したかどうかをそろえる必要がある。

関連資料
--------

* :ref:`fo-born-charge`
* :ref:`lo-to-splitting`
* :ref:`soft-mode`
* :ref:`landau-curie-weiss`

参考文献
--------

* M\. Born and K. Huang, *Dynamical Theory of Crystal Lattices*, Oxford University Press (1954).
* M\. E. Lines and A. M. Glass, *Principles and Applications of Ferroelectrics and Related Materials*, Clarendon Press (1977).

.. [DerGonzeLee] X. Gonze and C. Lee, “Dynamical matrices, Born effective charges, dielectric permittivity tensors, and interatomic force constants from density-functional perturbation theory,”
   *Phys. Rev. B* **55**, 10355–10368 (1997), `doi:10.1103/PhysRevB.55.10355 <https://doi.org/10.1103/PhysRevB.55.10355>`__.
.. [DerSouza] I. Souza, J. Íñiguez and D. Vanderbilt, “First-principles approach to insulators in finite electric fields,”
   *Phys. Rev. Lett.* **89**, 117602 (2002), `doi:10.1103/PhysRevLett.89.117602 <https://doi.org/10.1103/PhysRevLett.89.117602>`__.
.. [DerUmari] P. Umari and A. Pasquarello, “Ab initio molecular dynamics in a finite homogeneous electric field,”
   *Phys. Rev. Lett.* **89**, 157602 (2002), `doi:10.1103/PhysRevLett.89.157602 <https://doi.org/10.1103/PhysRevLett.89.157602>`__.
.. [DerLevineAllan] Z. H. Levine and D. C. Allan, “Linear optical response in silicon and germanium including self-energy effects,”
   *Phys. Rev. Lett.* **63**, 1719–1722 (1989), `doi:10.1103/PhysRevLett.63.1719 <https://doi.org/10.1103/PhysRevLett.63.1719>`__.
.. [DerDamjanovic] D. Damjanovic, “Ferroelectric, dielectric and piezoelectric properties of ferroelectric thin films and ceramics,”
   *Rep. Prog. Phys.* **61**, 1267–1324 (1998), `doi:10.1088/0034-4885/61/9/002 <https://doi.org/10.1088/0034-4885/61/9/002>`__.
