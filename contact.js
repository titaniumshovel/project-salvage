'use strict';

(() => {
  const form = document.getElementById('clue-form');
  // A standard HTML POST remains available if the enhanced flow isn't supported.
  if (!form || !window.fetch || !window.FormData || !window.AbortController) return;
  const fields = form.querySelector('fieldset');
  const status = form.querySelector('.send-state');
  const label = form.querySelector('.send-label');
  const again = form.querySelector('.anew');
  const copy = form.querySelector('.copy-message');
  const message = form.elements.namedItem('message');
  const address = new URL(form.action);
  const ready = label.textContent;
  let pending = false;

  function report(text, state) {
    status.dataset.state = state;
    status.textContent = text;
    if (copy) {
      copy.hidden = state !== 'error';
      copy.textContent = 'Copy message';
    }
  }

  function unconfirmed() {
    report('We couldn’t confirm delivery. Your note may already be in our inbox. Save a copy and wait a few minutes before sending again.', 'error');
  }

  function clearError() {
    message.setCustomValidity('');
    if (status.dataset.state === 'error') report('', '');
  }

  form.addEventListener('input', clearError);
  if (copy) copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(message.value);
      copy.textContent = 'Message copied';
    } catch {
      message.focus();
      message.select();
      copy.textContent = 'Text selected. Use Copy on your device.';
    }
  });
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
      report('Sending can take a few minutes. Keep this tab open and please send only once.', 'pending');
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
        unconfirmed();
        return;
      }
      form.reset();
      fields.hidden = true;
      again.hidden = false;
      report('Thank you. The email service accepted your message for Project Salvage.', 'sent');
      again.focus();
    } catch {
      unconfirmed();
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
