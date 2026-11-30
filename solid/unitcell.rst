.. _unitcell:

==============================
ブラベー格子と結晶系
==============================

ここでは、格子を対称性によって分類した14種類のブラベー格子型と、「格子系」および「結晶系」の関係を整理する。
続く7つの節では、結晶系ごとに、そこに現れる格子の慣用単位胞を3次元の図で示す。

**前提知識**: :ref:`基本並進ベクトル<lattice-translations>`、:ref:`格子定数<lattice-metric>`、
:ref:`慣用単位胞<lattice-unit-cells>`、:ref:`中心並進<centring-translation>`。

**学習目標**:

* ブラベー格子型が格子の何を分類したものかを説明でき、14の型を格子系と中心並進の記号（P、I、F、C、R）で読み取れる。
* 格子系と結晶系の違いを、三方晶系に菱面体格子と六方格子の両方が現れる例を用いて説明できる。

.. _bravais-lattice-types:

格子の分類
----------

格子は、\ :ref:`基本並進ベクトル<lattice-translations>`\ の長さや角度（\ :ref:`格子定数<lattice-metric>`）を連続的に変えれば無数に作れる。
これらを、格子が持つ対称性――すなわち、格子点の集合を自分自身に重ねる回転・鏡映と、
\ :ref:`慣用単位胞<lattice-unit-cells>`\ の\ :ref:`中心並進<centring-translation>`\ の種類――によって分類したものが\ **ブラベー（Bravais）格子型**\ である。
3次元空間では14種類が存在する。ここでいう14は格子の個数ではなく、対称性による「型」の数である。
なお、格子に置いた原子の配置まで含めた対称性は、結晶の\ :ref:`空間群<crystal-space-group>`\ で表す。

下の表の行は格子そのものの対称性に基づく\ **格子系**\ を示し、続く3次元の図を載せた各節の見出しは、
原子配置の対称性をもとに分類した\ **結晶系**\ を示している。
両者の多くは一対一に対応するが、菱面体格子系・六方格子系と三方晶系・六方晶系の組では、
一つの結晶系に複数の格子系が現れる。

.. list-table:: 3次元の14ブラベー格子型
   :header-rows: 1

   * - 格子系
     - 慣用単位胞の中心化
     - 種類数
   * - 三斜
     - P
     - 1
   * - 単斜
     - P, C
     - 2
   * - 直方（斜方）
     - P, C, I, F
     - 4
   * - 正方
     - P, I
     - 2
   * - 菱面体
     - R
     - 1
   * - 六方
     - P
     - 1
   * - 立方
     - P, I, F
     - 3
   * - 合計
     -
     - 14

表中の記号は、慣用単位胞における中心並進の種類を表す。それぞれの意味と慣用単位胞に含まれる格子点の数は次の通りである。

* **P（単純）**: 中心並進を持たない（格子点1個）。
* **I（体心）**: 単位胞の中心に格子点を持つ（格子点2個）。
* **F（面心）**: すべての面の中心に格子点を持つ（格子点4個）。
* **C（底心）**: 1組の向かい合う面の中心に格子点を持つ（格子点2個。軸の選び方によりA、Bとも書く）。
* **R（菱面体）**: 菱面体格子を表す。基本単位胞は菱面体であり、\ :ref:`六方軸の慣用単位胞<lt-rhombohedral-hexagonal>`\ をとると格子点3個を含む。

格子系と結晶系の対応で特に注意が必要なのが三方晶系と六方晶系である。
菱面体格子（R）を持つ結晶はすべて三方晶系に属する一方、三方晶系にはα石英のように六方格子（P）を持つ結晶もある。
これに対し、六方晶系の結晶が持つ格子は六方格子（P）に限られる。

------------------------------
三斜晶系
------------------------------

三斜格子（P）を含む。

.. raw:: html

    <div id="triclinic" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import triclinic from '../../_static/js/triclinic.js';
        triclinic();
    </script>

------------------------------
単斜晶系
------------------------------

単純単斜格子（P）、底心単斜格子（C）を含む。

.. raw:: html

    <div id="monoclinic" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import monoclinic from '../../_static/js/monoclinic.js';
        monoclinic();
    </script>

------------------------------
直方晶系
------------------------------

斜方晶系と呼ばれることもある。単純直方格子（P）、底心直方格子（C）、体心直方格子（I）、面心直方格子（F）を含む。

.. raw:: html

    <div id="orthorhombic" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import orthorhombic from '../../_static/js/orthorhombic.js';
        orthorhombic();
    </script>

------------------------------
正方晶系
------------------------------

単純正方格子（P）、体心正方格子（I）を含む。

.. raw:: html

    <div id="tetragonal" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import tetragonal from '../../_static/js/tetragonal.js';
        tetragonal();
    </script>

------------------------------
三方晶系
------------------------------

菱面体格子（rhombohedral lattice、R）を含む。三方晶系の結晶には、六方格子（P）を持つものもある。

.. raw:: html

    <div id="trigonal" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import trigonal from '../../_static/js/trigonal.js';
        trigonal();
    </script>

------------------------------
六方晶系
------------------------------

六方格子（P）を含む。

.. raw:: html

    <div id="hexagonal" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import hexagonal from '../../_static/js/hexagonal.js';
        hexagonal();
    </script>

------------------------------------------------
立方晶系
------------------------------------------------

単純立方格子（P）、体心立方格子（I）、面心立方格子（F）を含む。

.. raw:: html

    <div id="tetrahedral" style="width: 100%; height: 500px; margin-bottom: 20px;"></div>
    <script type="module">
        "use strict"
        import tetrahedral from '../../_static/js/tetrahedral.js';
        tetrahedral();
    </script>
