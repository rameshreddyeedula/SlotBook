// SlotBook small frontend enhancements can be added here.
document.querySelectorAll('input[type="date"]').forEach((input) => {
  const today = new Date();
  const localDate = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
    .toISOString().split('T')[0];
  input.min = localDate;
});
