### Визуалізація алгоритму злитям інтерактивним способом
```dot
digraph MergeSort {
  rankdir=TB;
  node [shape=box, style=filled, fillcolor=lightyellow, fontname="Consolas"];

  start [shape=Mdiamond, label="Початок"];
  end [shape=Msquare, label="Кінець"];

  start -> step1;

  subgraph cluster_0 {
    label="Ітерація 1 (порівняння пар)";
    color=lightgrey;
    style=filled;

    step1a [label="[79] + [97] → [79,97]"];
    step1b [label="[82] + [18] → [18,82]"];
    step1c [label="[20] + [2] → [2,20]"];
    step1d [label="[88] + [61] → [61,88]"];
    step1e [label="[17] → [17]"];

    step1a -> step1b -> step1c -> step1d -> step1e;
  }

  step1 -> step1a;

  subgraph cluster_1 {
    label="Ітерація 2 (об'єднання пар результатів)";
    color=lightblue;
    style=filled;

    step2a [label="[79,97] + [18,82] → [18,79,82,97]"];
    step2b [label="[2,20] + [61,88] → [2,20,61,88]"];
    step2c [label="[17] → [17]"];
    
    step2a -> step2b -> step2c;
  }

  step1e -> step2a;

  subgraph cluster_2 {
    label="Ітерація 3 (злиття великих частин)";
    color=lightpink;
    style=filled;

    step3a [label="[18,79,82,97] + [2,20,61,88] → [2,18,20,61,79,82,88,97]"];
    step3b [label="+ [17] → [2,17,18,20,61,79,82,88,97]"];
  }

  step2c -> step3a;
  step3a -> step3b;
  step3b -> end;
}
```

### Визуалізація алгоритму злитям рекурсивним способом
```dot
digraph MergeSort {
    node [shape=box, style=filled, color=lightyellow, fontname="Consolas"];

    start [label="Початок: [79, 97, 82, 18, 20, 2, 88, 61, 17]", shape=oval, color=lightblue];

    subgraph cluster_0 {
        label="Рівень 1 (розбиття)";
        color=lightgrey;
        A1 [label="[79, 97, 82, 18]"];
        A2 [label="[20, 2, 88, 61, 17]"];
    }

    subgraph cluster_1 {
        label="Рівень 2 (розбиття)";
        color=lightgrey;
        B1 [label="[79, 97]"];
        B2 [label="[82, 18]"];
        B3 [label="[20, 2]"];
        B4 [label="[88, 61, 17]"];
    }

    subgraph cluster_2 {
        label="Рівень 3 (розбиття)";
        color=lightgrey;
        C1 [label="[79]"];
        C2 [label="[97]"];
        C3 [label="[82]"];
        C4 [label="[18]"];
        C5 [label="[20]"];
        C6 [label="[2]"];
        C7 [label="[88]"];
        C8 [label="[61]"];
        C9 [label="[17]"];
    }

    subgraph cluster_3 {
        label="Рівень 4 (злиття)";
        color=lightgreen;
        M1 [label="[79, 97]"];
        M2 [label="[18, 82]"];
        M3 [label="[2, 20]"];
        M4 [label="[61, 17, 88]"];
    }

    subgraph cluster_4 {
        label="Рівень 5 (злиття)";
        color=lightgreen;
        M5 [label="[18, 79, 82, 97]"];
        M6 [label="[2, 17, 20, 61, 88]"];
    }

    subgraph cluster_5 {
        label="Фінальне злиття";
        color=lightgreen;
        Final [label="[2, 17, 18, 20, 61, 79, 82, 88, 97]", color=lightblue];
    }

    start -> A1;
    start -> A2;

    A1 -> B1;
    A1 -> B2;
    A2 -> B3;
    A2 -> B4;

    B1 -> C1;
    B1 -> C2;
    B2 -> C3;
    B2 -> C4;
    B3 -> C5;
    B3 -> C6;
    B4 -> C7;
    B4 -> C8;
    B4 -> C9;

    C1 -> M1;
    C2 -> M1;
    C3 -> M2;
    C4 -> M2;
    C5 -> M3;
    C6 -> M3;
    C7 -> M4;
    C8 -> M4;
    C9 -> M4;

    M1 -> M5;
    M2 -> M5;
    M3 -> M6;
    M4 -> M6;

    M5 -> Final;
    M6 -> Final;

    Final [shape=Msquare];
}
```

### Визуалізація алгоритму швидке сотрування
```dot
digraph QuickSort {
    node [shape=box, style=rounded, color=black, fontname="Arial"];

    QS0 [label="quicksort(0, 8)\n[79, 97, 82, 18, 20, 2, 88, 61, 17]"];
    QS1 [label="quicksort(0, 5)\n[79, 18, 20, 2, 61, 17]"];
    QS2 [label="quicksort(6, 8)\n[88, 97, 82]"];
    QS3 [label="quicksort(0, 2)\n[2, 18, 20]"];
    QS4 [label="quicksort(3, 5)\n[61, 79, 17]"];
    QS5 [label="quicksort(6, 7)\n[88, 82]"];
    QS6 [label="quicksort(8, 8)\n[97]"];

    QS0 -> QS1;
    QS0 -> QS2;
    QS1 -> QS3;
    QS1 -> QS4;
    QS2 -> QS5;
    QS2 -> QS6;
}

```