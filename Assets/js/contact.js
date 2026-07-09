/**
 * contact.js — OAE Contact Form Handler
 * Validates form fields, composes a pre-filled mailto link,
 * and shows a success toast notification.
 */

(function () {
  'use strict';

  /* ── CONFIG ────────────────────────────────────────────── */
  const OAE_EMAIL = 'oaeofficial123@gmail.com';
  const OAE_WHATSAPP = '2347051763835'; // international format, no +

  /* ── TOAST ─────────────────────────────────────────────── */
  function showToast(message, type) {
    // Remove any existing toast
    const existing = document.querySelector('.oae-toast');
    if (existing) existing.remove();

    const toast = document.createElement('div');
    toast.className = 'oae-toast oae-toast--' + (type || 'success');
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
      <span class="oae-toast__icon">${type === 'error' ? '✗' : '✓'}</span>
      <span class="oae-toast__msg">${message}</span>
    `;

    // Inject toast styles if not already present
    if (!document.getElementById('oae-toast-styles')) {
      const style = document.createElement('style');
      style.id = 'oae-toast-styles';
      style.textContent = `
        .oae-toast {
          position: fixed;
          bottom: 28px;
          right: 24px;
          display: flex;
          align-items: center;
          gap: 10px;
          padding: 14px 22px;
          border-radius: 10px;
          font-family: inherit;
          font-size: 0.95rem;
          font-weight: 500;
          color: #fff;
          box-shadow: 0 8px 28px rgba(0,0,0,0.18);
          z-index: 9999;
          animation: oaeToastIn 0.35s cubic-bezier(0.34,1.56,0.64,1) forwards;
          max-width: 360px;
        }
        .oae-toast--success { background: #1db97a; }
        .oae-toast--error   { background: #d9534f; }
        .oae-toast__icon { font-size: 1.1rem; flex-shrink: 0; }
        @keyframes oaeToastIn {
          from { opacity: 0; transform: translateY(20px) scale(0.94); }
          to   { opacity: 1; transform: translateY(0)    scale(1);    }
        }
        @keyframes oaeToastOut {
          from { opacity: 1; transform: translateY(0)    scale(1);    }
          to   { opacity: 0; transform: translateY(20px) scale(0.94); }
        }
      `;
      document.head.appendChild(style);
    }

    document.body.appendChild(toast);

    // Auto-dismiss after 4.5 s
    setTimeout(() => {
      toast.style.animation = 'oaeToastOut 0.3s ease forwards';
      setTimeout(() => toast.remove(), 320);
    }, 4500);
  }

  /* ── VALIDATION ─────────────────────────────────────────── */
  function validateEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim());
  }

  function markField(field, valid, msg) {
    field.style.borderColor = valid ? '#1db97a' : '#d9534f';
    field.style.outline     = 'none';

    // Show / hide inline error
    let errEl = field.parentElement.querySelector('.oae-field-error');
    if (!valid) {
      if (!errEl) {
        errEl = document.createElement('small');
        errEl.className = 'oae-field-error';
        errEl.style.cssText = 'color:#d9534f;font-size:0.8rem;margin-top:4px;display:block;';
        field.parentElement.appendChild(errEl);
      }
      errEl.textContent = msg;
    } else if (errEl) {
      errEl.remove();
    }
    return valid;
  }

  /* ── MAIN HANDLER ──────────────────────────────────────── */
  document.addEventListener('DOMContentLoaded', function () {
    const form    = document.getElementById('contact-form');
    const nameEl  = document.getElementById('name');
    const emailEl = document.getElementById('email');
    const msgEl   = document.getElementById('message');
    const btn     = document.getElementById('contact-submit-btn');

    if (!form) return; // Page doesn't have the form — exit silently

    /* WhatsApp quick-contact button */
    const waBtn = document.getElementById('contact-whatsapp-btn');
    if (waBtn) {
      waBtn.addEventListener('click', function () {
        const text = encodeURIComponent(
          'Hello OAE, I found your website and would like to get in touch.'
        );
        window.open(`https://wa.me/${OAE_WHATSAPP}?text=${text}`, '_blank');
      });
    }

    /* Live validation on blur */
    if (nameEl) nameEl.addEventListener('blur', () => {
      markField(nameEl, nameEl.value.trim().length >= 2, 'Please enter your full name (at least 2 characters).');
    });
    if (emailEl) emailEl.addEventListener('blur', () => {
      markField(emailEl, validateEmail(emailEl.value), 'Please enter a valid email address.');
    });
    if (msgEl) msgEl.addEventListener('blur', () => {
      markField(msgEl, msgEl.value.trim().length >= 20, 'Your message must be at least 20 characters long.');
    });

    /* Form submit */
    form.addEventListener('submit', function (e) {
      e.preventDefault();

      const name    = nameEl  ? nameEl.value.trim()  : '';
      const email   = emailEl ? emailEl.value.trim()  : '';
      const message = msgEl   ? msgEl.value.trim()    : '';

      // Validate all fields
      const nameOk  = markField(nameEl,  name.length >= 2,       'Please enter your full name (at least 2 characters).');
      const emailOk = markField(emailEl, validateEmail(email),   'Please enter a valid email address.');
      const msgOk   = markField(msgEl,   message.length >= 20,   'Your message must be at least 20 characters long.');

      if (!nameOk || !emailOk || !msgOk) {
        showToast('Please fix the highlighted fields before sending.', 'error');
        return;
      }

      // Build a mailto link with pre-filled subject and body
      const subject = encodeURIComponent(`OAE Contact Form — Message from ${name}`);
      const body    = encodeURIComponent(
        `Name: ${name}\nEmail: ${email}\n\nMessage:\n${message}\n\n---\nSent via OAE Contact Form`
      );
      const mailto  = `mailto:${OAE_EMAIL}?subject=${subject}&body=${body}`;

      // Open the mail client
      window.location.href = mailto;

      // Show success toast
      showToast('Opening your email client… Thank you for reaching out! 🎉', 'success');

      // Reset the form after short delay
      setTimeout(() => {
        form.reset();
        [nameEl, emailEl, msgEl].forEach(el => {
          if (el) el.style.borderColor = '';
        });
        if (btn) {
          btn.textContent = 'Message Sent ✓';
          btn.style.background = '#0e9a62';
          setTimeout(() => {
            btn.textContent = 'Send Message';
            btn.style.background = '';
          }, 3500);
        }
      }, 800);
    });
  });
})();
