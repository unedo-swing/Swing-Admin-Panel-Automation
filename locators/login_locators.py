class LoginLocators:

    # ── Email ──────────────────────────────────────────────────────────────────
    # Anchor: label whose text is "Email" → its following-sibling input[type=email]
    input_email = "//label[normalize-space(text())='Email']/following-sibling::input[@type='email']"

    # ── Password ───────────────────────────────────────────────────────────────
    # Anchor: label whose text is "Password" → following-sibling div → input[type=password] inside it
    input_password = "//label[normalize-space(text())='Password']/following-sibling::div//input[@type='password']"

    # Toggle password visibility eye-button (sibling of the password input)
    button_show_password = "//input[@type='password']/following-sibling::button[@aria-label='Show password']"

    # ── Buttons ────────────────────────────────────────────────────────────────
    # Submit button lives inside the <form>; type=submit is the strongest anchor
    button_login = "//form//button[@type='submit' and normalize-space(text())='MASUK']"

    # Partner login button sits outside the <form>, after it
    button_login_to_partner = "//form/following-sibling::button[normalize-space(text())='MASUK KE PARTNER']"

    # ── Page structure ─────────────────────────────────────────────────────────
    heading_welcome_back = "//h1[normalize-space(text())='Welcome back']"
    img_logo             = "//a[@href='/']/img[@src='/logo.png']"
