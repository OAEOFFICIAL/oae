// login.js — client-side behavior for login page
document.addEventListener('DOMContentLoaded', function(){
  const form = document.getElementById('login-form');
  const msg = document.getElementById('login-msg');
  const pass = document.getElementById('login-password');
  const toggle = document.querySelector('.password-toggle');

  function setMsg(text, ok){ msg.textContent = text; msg.style.color = ok ? 'green' : '#b00020'; }

  if (toggle && pass) {
    toggle.addEventListener('click', function(){
      if (pass.type === 'password') { pass.type = 'text'; toggle.textContent = 'Hide'; }
      else { pass.type = 'password'; toggle.textContent = 'Show'; }
      pass.focus();
    });
  }

  form.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    const data = new FormData(form);
    const email = (data.get('email')||'').trim();
    const password = data.get('password')||'';
    if (!email || !password) { setMsg('Please provide email and password.', false); return; }
    
    // --- Real Mock Login Check ---
    let users = [];
    const existingUsers = localStorage.getItem('oae_registered_users');
    if (existingUsers) {
        users = JSON.parse(existingUsers);
    }
    
    // Fallback for the "demo" backdoor account if they haven't registered
    if (password === 'demo' && !users.find(u => u.email === email)) {
        setMsg('Demo Login successful. Redirecting...', true); 
        localStorage.setItem('oae_user', JSON.stringify({ name: "Demo User", email: email }));
        setTimeout(()=> window.location='dashboard.html', 800);
        return;
    }
    
    const validUser = users.find(u => u.email === email && u.password === password);
    
    if (validUser) { 
        // Check if user accepted terms
        if (!validUser.termsAccepted) {
            setMsg('Please sign up again and accept the Terms and Conditions to continue.', false);
            setTimeout(() => {
                window.location.href = 'signup.htm';
            }, 2000);
            return;
        }
        
        setMsg('Login successful. Redirecting to your Dashboard...', true); 
        const sessionData = {
            name: validUser.name, 
            email: validUser.email,
            age: validUser.age,
            education: validUser.education,
            birthdate: validUser.birthdate,
            phone: validUser.phone
        };
        
        // Add education-specific fields to session
        if (validUser.education === 'primary') {
            sessionData.primaryClass = validUser.primaryClass;
        } else if (validUser.education === 'secondary') {
            sessionData.secondaryClass = validUser.secondaryClass;
            if (validUser.secondaryClass === 'ss1' || validUser.secondaryClass === 'ss2' || validUser.secondaryClass === 'ss3') {
                sessionData.secondaryDept = validUser.secondaryDept;
            }
        } else if (validUser.education === 'tertiary') {
            sessionData.institution = validUser.institution;
            sessionData.course = validUser.course;
            sessionData.department = validUser.department;
            sessionData.level = validUser.level;
        }
        
        localStorage.setItem('oae_user', JSON.stringify(sessionData));
        setTimeout(()=> window.location='dashboard.html', 800); 
    } else { 
        setMsg('<i class="fas fa-exclamation-triangle"></i> Invalid email or password. Please try again.', false); 
    }
  });
});
