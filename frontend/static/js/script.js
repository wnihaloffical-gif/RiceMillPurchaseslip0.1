document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('purchaseForm');
    const dateInput = document.getElementById('date');
    const billNoInput = document.getElementById('bill_no');
    const quantityInput = document.getElementById('quantity');
    const rateInput = document.getElementById('rate');
    const subtotalInput = document.getElementById('subtotal');
    const totalDeductionsInput = document.getElementById('total_deductions');
    const netTotalDisplay = document.getElementById('net_total');
    const clearBtn = document.getElementById('clearBtn');

    dateInput.valueAsDate = new Date();

    fetchNextBillNo();

    function fetchNextBillNo() {
        fetch('/api/next-bill-no')
            .then(response => response.json())
            .then(data => {
                billNoInput.value = data.bill_no;
            })
            .catch(error => {
                console.error('Error fetching bill number:', error);
                billNoInput.value = '1';
            });
    }

    function calculateTotals() {
        const quantity = parseFloat(quantityInput.value) || 0;
        const rate = parseFloat(rateInput.value) || 0;
        const subtotal = quantity * rate;

        subtotalInput.value = subtotal.toFixed(2);

        const deductions = document.querySelectorAll('.deduction');
        let totalDeductions = 0;

        deductions.forEach(deduction => {
            totalDeductions += parseFloat(deduction.value) || 0;
        });

        totalDeductionsInput.value = totalDeductions.toFixed(2);

        const netTotal = subtotal - totalDeductions;
        netTotalDisplay.textContent = netTotal.toFixed(2);
    }

    quantityInput.addEventListener('input', calculateTotals);
    rateInput.addEventListener('input', calculateTotals);

    document.querySelectorAll('.deduction').forEach(input => {
        input.addEventListener('input', calculateTotals);
    });

    form.addEventListener('submit', async function(e) {
        e.preventDefault();

        const formData = new FormData(form);
        const data = {};

        formData.forEach((value, key) => {
            data[key] = value;
        });

        try {
            const response = await fetch('/api/add-slip', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                alert('Purchase slip saved successfully!');

                window.open(`/print/${result.slip_id}`, '_blank');

                form.reset();
                dateInput.valueAsDate = new Date();
                fetchNextBillNo();
                calculateTotals();
            } else {
                alert('Error saving slip: ' + result.message);
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Error saving purchase slip');
        }
    });

    clearBtn.addEventListener('click', function() {
        if (confirm('Are you sure you want to clear the form?')) {
            form.reset();
            dateInput.valueAsDate = new Date();
            fetchNextBillNo();
            calculateTotals();
        }
    });

    calculateTotals();
});
