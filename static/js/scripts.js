
<script>
AOS.init({ duration: 1000 }); // Настройка анимации
</script>

<script>
  document.getElementById('bookingButton').addEventListener('click', function () {
    document.getElementById('calendarContainer').classList.toggle('hidden');
  });

  document.getElementById('bookingDate').addEventListener('change', function () {
    document.getElementById('registrationForm').classList.remove('hidden');
  });
</script>

