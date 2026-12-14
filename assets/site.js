// Preview-only quote form: opens the visitor's email app with the request filled in.
// Swap for a real form service (e.g. Formspree) before launch so photos can be attached.
document.querySelectorAll('form.quote').forEach(function (f) {
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var out = f.querySelector('.form-status');
    var v = function (n) { var el = f.elements[n]; return el ? el.value.trim() : ''; };
    if (!v('name') || !v('phone') || !v('email')) {
      out.textContent = 'Please fill in your name, phone number and email.';
      return;
    }
    var body = 'Name: ' + v('name') + '\nPhone: ' + v('phone') + '\nEmail: ' + v('email') +
      (v('address') ? '\nAddress: ' + v('address') : '') +
      (f.elements.list && f.elements.list.checked ? '\nPlease add me to the email list.' : '');
    var files = f.elements.photos && f.elements.photos.files.length;
    window.location.href = 'mailto:INFO@CoolingWizardsHeatingandAir.com?subject=' +
      encodeURIComponent('Free estimate request') + '&body=' + encodeURIComponent(body);
    out.textContent = 'Your email app should open with this request filled in' +
      (files ? '. Attach your photos there before sending.' : '.') +
      ' If it does not, call 214-466-7545.';
  });
});
