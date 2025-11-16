# compiler generated code

main:
li $t0, 1
LOOP:
li $t1, 15
div $t0, $t1
mfhi $t2
beq $t2, $zero, FIZZBUZZ
li $t1, 3
div $t0, $t1
mfhi $t2
beq $t2, $zero, FIZZ
li $t1, 5
div $t0, $t1
mfhi $t2
beq $t2, $zero, BUZZ
move $a0, $t0
li $v0, 1
syscall
li $v0, 11
li $a0, 10
syscall
j STEP
FIZZBUZZ:
li $v0, 11
li $a0, 70
syscall
li $a0, 105
syscall
li $a0, 122
syscall
li $a0, 122
syscall
li $a0, 66
syscall
li $a0, 117
syscall
li $a0, 122
syscall
li $a0, 122
syscall
li $v0, 11
li $a0, 10
syscall
j STEP
FIZZ:
li $v0, 11
li $a0, 70
syscall
li $a0, 105
syscall
li $a0, 122
syscall
li $a0, 122
syscall
li $v0, 11
li $a0, 10
syscall
j STEP
BUZZ:
li $v0, 11
li $a0, 66
syscall
li $a0, 117
syscall
li $a0, 122
syscall
li $a0, 122
syscall
li $v0, 11
li $a0, 10
syscall
STEP:
addi $t0, $t0, 1
li $t1, 100
slt $t2, $t1, $t0
bne $t2, $zero, END
j LOOP
END:
li $v0, 10
syscall
