'use strict';

(() => {
  const form = document.getElementById('clue-form');
  // A standard HTML POST remains available if the enhanced flow isn't supported.
  if (!form || !window.fetch || !window.FormData || !window.AbortController) return;
  const fields = form.querySelector('fieldset');
  const status = form.querySelector('.send-state');
  const label = form.querySelector('.send-label');
  const again = form.querySelector('.anew');
  const message = form.elements.namedItem('message');
  const address = new URL(form.action);
  const ready = label.textContent;
  let pending = false;

  function report(text, state) {
    status.dataset.state = state;
    status.textContent = text;
  }

  function clearError() {
    message.setCustomValidity('');
    if (status.dataset.state === 'error') report('', '');
  }

  form.addEventListener('input', clearError);
  again.addEventListener('click', () => {
    fields.hidden = false;
    again.hidden = true;
    report('', '');
    message.focus();
  });

  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (pending || fields.hidden) return;
    if (!message.value.trim()) {
      message.setCustomValidity('Please write a message before sending.');
      message.reportValidity();
      return;
    }
    const payload = new FormData(form);
    if (payload.get('_honey')) {
      report('Please turn off autofill for this form and try again.', 'error');
      return;
    }
    payload.set('message', message.value.trim());
    const name = String(payload.get('name') || '').trim();
    if (name) payload.set('name', name);
    else payload.delete('name');
    payload.set('email', payload.get('email').trim());

    pending = true;
    fields.disabled = true;
    fields.setAttribute('aria-busy', 'true');
    label.textContent = 'Sending…';
    report('Sending your message…', 'pending');
    const controller = new AbortController();
    const slow = setTimeout(() => {
      report('Sending can take a minute or two. Keep this tab open and please send only once.', 'pending');
    }, 8000);
    const limit = setTimeout(() => controller.abort(), 240000);
    try {
      const response = await fetch(new URL('/ajax' + address.pathname, address.origin), {
        method: 'POST',
        body: payload,
        credentials: 'omit',
        headers: { Accept: 'application/json' },
        referrerPolicy: 'strict-origin',
        signal: controller.signal
      });
      const result = await response.json();
      if (!response.ok || ![true, 'true'].includes(result.success) ||
          /activat|confirm your email|captcha/i.test(result.message || '')) {
        report('The email service did not confirm your message. Your text is still here. Please save a copy and try again later.', 'error');
        return;
      }
      form.reset();
      fields.hidden = true;
      again.hidden = false;
      report('Thank you. The email service accepted your message for Project Salvage.', 'sent');
      again.focus();
    } catch {
      report('We couldn’t confirm delivery. Your text is still here. Please save a copy and wait before trying again to avoid a duplicate.', 'error');
    } finally {
      clearTimeout(slow);
      clearTimeout(limit);
      fields.disabled = false;
      fields.removeAttribute('aria-busy');
      label.textContent = ready;
      pending = false;
    }
  });
})();
