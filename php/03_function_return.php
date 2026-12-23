<?php
// പാഠം 3-ന്റെ PHP രൂപം (lessons/03_function_return.py-യുമായി ഒത്തുനോക്കാൻ)

$a = [
    ['name' => 'Anu', 'mark' => 92],
    ['name' => 'Rahul', 'mark' => 67],
    ['name' => 'Meera', 'mark' => 35]
];

function show_grades($students) {
    $passed = 0;
    foreach ($students as $d) {
        $mark = $d['mark'];
        if ($mark >= 80) {
            echo $d['name'] . " : A\n";
            $passed++;
        } elseif ($mark >= 50) {
            echo $d['name'] . " : B\n";
            $passed++;
        } else {
            echo $d['name'] . " : Fail\n";
        }
    }
    return $passed;
}

$result = show_grades($a);
echo "Passed: $result\n";
