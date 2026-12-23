<?php
// ഇത് Python-ലേക്ക് മാറ്റുക: exercises/04_tea_shop_bill.py

$items = [
    ['name' => 'Chaya', 'price' => 12],
    ['name' => 'Porotta', 'price' => 15],
    ['name' => 'Vada', 'price' => 10]
];

function total_price($items) {
    $total = 0;
    foreach ($items as $item) {
        $total += $item['price'];
    }
    return $total;
}

echo "Total: " . total_price($items) . "\n";
