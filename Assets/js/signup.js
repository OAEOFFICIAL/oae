// ===== OAE Signup Form Script =====
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("signup-form");
  const msg = document.getElementById("signup-msg");

  function showMsg(text, success = false) {
    msg.innerHTML = text;
    msg.style.color = success ? "#007b3e" : "#b00020";
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    msg.textContent = "";

    const data = new FormData(form);
    const name = (data.get("name") || "").trim();
    const email = (data.get("email") || "").trim();
    const password = data.get("password") || "";
    const confirm = data.get("confirm") || "";
    const age = data.get("age") || "";
    const education = data.get("education") || "";
    const birthdate = data.get("birthdate") || "";
    const phone = (data.get("phone") || "").trim();
    const terms = data.get("terms");
    
    // Education-specific fields
    const primaryClass = data.get("primaryClass") || "";
    const secondaryClass = data.get("secondaryClass") || "";
    const secondaryDept = (data.get("secondaryDept") || "").trim();
    const institution = (data.get("institution") || "").trim();
    const course = (data.get("course") || "").trim();
    const department = (data.get("department") || "").trim();
    const level = data.get("level") || "";

    // --- Validation Checks ---
    if (!name || !email || !password || !confirm || !age || !education || !birthdate) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> Please fill in all required fields.');
      return;
    }

    if (password.length < 6) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> Password must be at least 6 characters long.');
      return;
    }

    if (password !== confirm) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> Passwords do not match.');
      return;
    }
    
    if (!terms) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> You must agree to the Terms and Conditions.');
      return;
    }

    if (age < 10 || age > 100) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> Please enter a valid age between 10 and 100.');
      return;
    }
    
    // Validate education-specific fields
    if (education === 'primary' && !primaryClass) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> Please select your class.');
      return;
    }
    if (education === 'secondary' && !secondaryClass) {
      showMsg('<i class="fas fa-exclamation-triangle"></i> Please select your class.');
      return;
    }
    if (education === 'tertiary') {
      if (!institution || !course || !department || !level) {
        showMsg('<i class="fas fa-exclamation-triangle"></i> Please fill in all tertiary education details.');
        return;
      }
    }
    // --- Real Mock Registration ---
    
    // Strict Email Regex Validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
        showMsg('<i class="fas fa-exclamation-triangle"></i> Please enter a valid email address format.');
        return;
    }

    // Strict Name Validation (Reject 'Tee')
    if (name.toLowerCase().includes("tee")) {
        showMsg('<i class="fas fa-exclamation-triangle"></i> Please enter your real name. \'Tee\' is not allowed.');
        return;
    }

    // Prevent using placeholder email
    if (email.toLowerCase() === "oae@example.com") {
        showMsg('<i class="fas fa-exclamation-triangle"></i> Please enter your real email, not the placeholder example.');
        return;
    }

    // 1. Get existing users
    let users = [];
    const existingUsers = localStorage.getItem('oae_registered_users');
    if (existingUsers) {
        users = JSON.parse(existingUsers);
    }
    
    // 2. Check if email already exists
    const userExists = users.find(u => u.email === email);
    if (userExists) {
        showMsg("⚠️ An account with this email already exists. Please log in.");
        return;
    }
    
    // 3. Register user with additional fields
    const userData = {
      name: name,
      email: email,
      password: password,
      age: age,
      education: education,
      birthdate: birthdate,
      phone: phone,
      termsAccepted: true,
      createdAt: new Date().toISOString()
    };
    
    // Add education-specific fields
    if (education === 'primary') {
      userData.primaryClass = primaryClass;
    } else if (education === 'secondary') {
      userData.secondaryClass = secondaryClass;
      if (secondaryClass === 'ss1' || secondaryClass === 'ss2' || secondaryClass === 'ss3') {
        userData.secondaryDept = secondaryDept;
      }
    } else if (education === 'tertiary') {
      userData.institution = institution;
      userData.course = course;
      userData.department = department;
      userData.level = level;
    }
    
    users.push(userData);
    localStorage.setItem('oae_registered_users', JSON.stringify(users));

    // 4. Log them in instantly
    showMsg('<i class="fas fa-check-circle"></i> Account created successfully. Redirecting to your Dashboard...', true);
    
    const sessionData = {
      name: name,
      email: email,
      age: age,
      education: education,
      birthdate: birthdate,
      phone: phone
    };
    
    // Add education-specific fields to session
    if (education === 'primary') {
      sessionData.primaryClass = primaryClass;
    } else if (education === 'secondary') {
      sessionData.secondaryClass = secondaryClass;
      if (secondaryClass === 'ss1' || secondaryClass === 'ss2' || secondaryClass === 'ss3') {
        sessionData.secondaryDept = secondaryDept;
      }
    } else if (education === 'tertiary') {
      sessionData.institution = institution;
      sessionData.course = course;
      sessionData.department = department;
      sessionData.level = level;
    }
    
    localStorage.setItem('oae_user', JSON.stringify(sessionData));

    setTimeout(() => {
      window.location.href = "/dashboard.html";
    }, 1500);
  });
});
