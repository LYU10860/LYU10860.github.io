import sys

p = 'inquiry.html'
s = open(p, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        print('MISMATCH count=%d for: %s' % (n, old[:80]))
        sys.exit(1)
    s = s.replace(old, new)


rep('<label for="f-email">Email</label>',
    '<label for="f-email">Email <span class="req">*</span></label>')

rep('<input id="f-email" name="email" type="email" placeholder="you@company.com" autocomplete="email">',
    '<input id="f-email" name="email" type="email" placeholder="you@company.com" autocomplete="email" required aria-required="true">')

rep('<label for="f-name">Your name</label>',
    '<label for="f-name">Your name <span class="req">*</span></label>')

rep('<input id="f-name" name="name" type="text" placeholder="e.g. Ahmed" autocomplete="name">',
    '<input id="f-name" name="name" type="text" placeholder="e.g. Ahmed" autocomplete="name" required aria-required="true">')

rep('<label for="f-msg">Anything else we should know</label>',
    '<label for="f-msg">Anything else we should know <span class="req">*</span></label>')

rep('<textarea id="f-msg" name="message" placeholder="Target price, finish, packing requirement, delivery schedule..."></textarea>',
    '<textarea id="f-msg" name="message" placeholder="Target price, finish, packing requirement, delivery schedule..." required aria-required="true"></textarea>')

rep("    if(!d.wa) problems.push('WhatsApp number');",
    "    if(!d.wa) problems.push('WhatsApp number');\n"
    "    if(!d.name) problems.push('your name');\n"
    "    if(!d.email) problems.push('your email');\n"
    "    if(!d.msg) problems.push('what you need');")

rep("    if(d.wa.replace(/[^0-9]/g,'').length < 7){",
    "    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(d.email)){\n"
    "      setStatus('Please enter a valid email address, e.g. you@company.com.', 'err');\n"
    "      return null;\n"
    "    }\n"
    "    if(d.wa.replace(/[^0-9]/g,'').length < 7){")

open(p, 'w', encoding='utf-8').write(s)
print('patched ok')
