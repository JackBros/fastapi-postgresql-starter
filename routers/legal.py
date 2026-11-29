from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["Legal"])

_LAST_UPDATED_EN = "November 2026"
_LAST_UPDATED_TR = "Kasım 2026"
_CONTACT_EMAIL = "support@ironlog.app"


def _render_legal_page(
    *,
    title: str,
    subtitle: str,
    active_path: str,
    en_html: str,
    tr_html: str,
) -> str:
    def _nav_link(path: str, label: str) -> str:
        active_class = "nav-link active" if path == active_path else "nav-link"
        return f'<a class="{active_class}" href="{path}">{label}</a>'

    nav_html = (
        _nav_link("/privacy", "Privacy / Gizlilik")
        + _nav_link("/terms", "Terms & EULA / Koşullar")
        + _nav_link("/delete-account", "Delete Account / Hesap Silme")
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="color-scheme" content="dark" />
  <title>{title} — IronLog</title>
  <style>
    :root {{
      --bg: #0B0E14;
      --surface: #151B26;
      --surface-elevated: #1C2433;
      --border: #263145;
      --primary: #C6FF00;
      --gold: #FFB800;
      --danger: #FF5C5C;
      --text: #F3F4F6;
      --muted: #9CA3AF;
    }}
    * {{
      box-sizing: border-box;
    }}
    html {{
      scroll-behavior: smooth;
    }}
    body {{
      margin: 0;
      padding: 0;
      background-color: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, Helvetica, Arial, sans-serif;
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }}
    .container {{
      max-width: 820px;
      margin: 0 auto;
      padding: 28px 18px 64px;
    }}
    .header {{
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 24px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--border);
    }}
    .brand-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
    }}
    .brand {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-weight: 800;
      font-size: 1.15rem;
      letter-spacing: -0.02em;
      color: var(--text);
      text-decoration: none;
    }}
    .brand-badge {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 32px;
      height: 32px;
      border-radius: 9px;
      background: linear-gradient(135deg, var(--primary), #8EE000);
      color: #0B0E14;
      font-weight: 900;
      font-size: 0.95rem;
    }}
    .lang-jump {{
      display: inline-flex;
      gap: 8px;
    }}
    .pill {{
      display: inline-block;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
      text-decoration: none;
      color: var(--text);
      background-color: var(--surface);
      border: 1px solid var(--border);
    }}
    .pill:hover {{
      border-color: var(--primary);
      color: var(--primary);
    }}
    .nav {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .nav-link {{
      padding: 7px 12px;
      border-radius: 10px;
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--muted);
      background-color: var(--surface);
      border: 1px solid var(--border);
      text-decoration: none;
    }}
    .nav-link.active {{
      color: #0B0E14;
      background-color: var(--primary);
      border-color: var(--primary);
    }}
    h1 {{
      margin: 6px 0 4px;
      font-size: 1.75rem;
      line-height: 1.25;
      letter-spacing: -0.02em;
    }}
    .subtitle {{
      margin: 0;
      color: var(--muted);
      font-size: 0.95rem;
    }}
    .card {{
      background-color: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 22px 20px;
      margin-bottom: 22px;
    }}
    .section-tag {{
      display: inline-block;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 0.74rem;
      font-weight: 800;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: #0B0E14;
      background-color: var(--primary);
      margin-bottom: 10px;
    }}
    .section-tag.gold {{
      background-color: var(--gold);
    }}
    h2 {{
      margin: 4px 0 12px;
      font-size: 1.35rem;
      color: var(--text);
    }}
    h3 {{
      margin: 20px 0 8px;
      font-size: 1.04rem;
      color: var(--primary);
    }}
    p {{
      margin: 0 0 12px;
      color: #D1D5DB;
      font-size: 0.96rem;
    }}
    ul, ol {{
      margin: 0 0 14px;
      padding-left: 20px;
      color: #D1D5DB;
      font-size: 0.95rem;
    }}
    li {{
      margin-bottom: 6px;
    }}
    strong {{
      color: var(--text);
    }}
    a {{
      color: var(--primary);
    }}
    .callout {{
      background-color: var(--surface-elevated);
      border-left: 3px solid var(--gold);
      border-radius: 10px;
      padding: 12px 14px;
      margin: 14px 0;
      font-size: 0.93rem;
      color: #E5E7EB;
    }}
    .callout.danger {{
      border-left-color: var(--danger);
    }}
    .meta {{
      font-size: 0.85rem;
      color: var(--muted);
      margin-bottom: 14px;
    }}
    .footer {{
      text-align: center;
      color: var(--muted);
      font-size: 0.84rem;
      padding-top: 12px;
      border-top: 1px solid var(--border);
    }}
    @media (max-width: 520px) {{
      .container {{
        padding: 20px 14px 48px;
      }}
      h1 {{
        font-size: 1.45rem;
      }}
      .card {{
        padding: 18px 16px;
      }}
    }}
  </style>
</head>
<body>
  <main class="container">
    <header class="header">
      <div class="brand-row">
        <a class="brand" href="/privacy">
          <span class="brand-badge">IL</span>
          <span>IronLog — AI Fitness Coach</span>
        </a>
        <div class="lang-jump">
          <a class="pill" href="#english">English</a>
          <a class="pill" href="#turkish">Türkçe</a>
        </div>
      </div>
      <nav class="nav" aria-label="Legal navigation">
        {nav_html}
      </nav>
      <div>
        <h1>{title}</h1>
        <p class="subtitle">{subtitle}</p>
      </div>
    </header>

    <section id="english" class="card">
      <span class="section-tag">English</span>
      {en_html}
    </section>

    <section id="turkish" class="card">
      <span class="section-tag gold">Türkçe</span>
      {tr_html}
    </section>

    <footer class="footer">
      <p>IronLog &bull; Package ID: <strong>com.ironlog.aicoach</strong> &bull; Contact: <a href="mailto:{_CONTACT_EMAIL}">{_CONTACT_EMAIL}</a></p>
    </footer>
  </main>
</body>
</html>"""


@router.get("/privacy", response_class=HTMLResponse)
def privacy_policy() -> HTMLResponse:
    en_html = f"""
      <h2>Privacy Policy</h2>
      <p class="meta">Effective Date: {_LAST_UPDATED_EN} &bull; Application: IronLog (com.ironlog.aicoach)</p>
      <p>
        IronLog ("we", "our", or "us") respects your privacy and is committed to protecting your personal data.
        This Privacy Policy explains what information we collect, how it is processed, and the controls you have
        over your account and workout data.
      </p>

      <h3>1. Information We Collect</h3>
      <ul>
        <li><strong>Account Data:</strong> Your email address and securely hashed password (we never store plaintext passwords).</li>
        <li><strong>Workout Records:</strong> Exercise names, weights, repetitions, muscle groups, and session timestamps that you log in the app.</li>
        <li><strong>Subscription &amp; Device Identifiers:</strong> An internal user identifier (<code>app_user_id</code>), subscription status (Free / PRO), daily AI usage counter, and purchase/device tokens required to validate store entitlements.</li>
      </ul>

      <h3>2. AI Coaching &amp; Gemini Data Processing</h3>
      <p>
        When you choose to run an AI workout performance analysis or generate a personalized training plan,
        IronLog transmits your recent workout history and selected training preferences over encrypted HTTPS
        to the <strong>Google Gemini API</strong> solely to produce your coaching insights.
        Your email address and authentication credentials are not shared in AI prompts.
      </p>

      <h3>3. Subscriptions &amp; RevenueCat Verification</h3>
      <p>
        In-app purchases and auto-renewable subscriptions are billed exclusively by the <strong>Apple App Store</strong>
        or <strong>Google Play Store</strong>. We use <strong>RevenueCat</strong> to verify purchase receipts and
        synchronize your PRO subscription entitlement with your IronLog account. IronLog never collects or stores
        your credit card or banking information.
      </p>

      <h3>4. Data Security &amp; Retention</h3>
      <p>
        All network communication between the IronLog mobile app and our backend servers uses HTTPS/TLS encryption.
        We retain your account and workout logs only while your account remains active. We do not sell, rent, or
        trade your personal data to third-party advertisers.
      </p>

      <h3>5. Your Rights &amp; Permanent Account Deletion</h3>
      <p>
        You may permanently delete your account and all associated workout records at any time directly inside the app
        under <strong>Profile &amp; Settings &gt; Delete Account Permanently</strong>. For full instructions, visit our
        <a href="/delete-account">Account Deletion page</a>.
      </p>

      <h3>6. Contact Us</h3>
      <p>
        If you have questions regarding this Privacy Policy or your personal data, please contact us at
        <a href="mailto:{_CONTACT_EMAIL}">{_CONTACT_EMAIL}</a>.
      </p>
    """

    tr_html = f"""
      <h2>Gizlilik Politikası</h2>
      <p class="meta">Yürürlük Tarihi: {_LAST_UPDATED_TR} &bull; Uygulama: IronLog (com.ironlog.aicoach)</p>
      <p>
        IronLog olarak gizliliğinize saygı duyuyor ve kişisel verilerinizi korumayı taahhüt ediyoruz.
        Bu Gizlilik Politikası, hangi verilerin toplandığını, nasıl işlendiğini ve verileriniz üzerindeki
        kontrol haklarınızı açıklar.
      </p>

      <h3>1. Topladığımız Veriler</h3>
      <ul>
        <li><strong>Hesap Bilgileri:</strong> E-posta adresiniz ve güvenli şekilde özetlenmiş (hash'lenmiş) şifreniz (şifreler asla düz metin olarak saklanmaz).</li>
        <li><strong>Antrenman Kayıtları:</strong> Uygulamaya eklediğiniz egzersiz adları, ağırlık değerleri, tekrar sayıları, kas grupları ve tarih/saat bilgileri.</li>
        <li><strong>Abonelik ve Cihaz Kimlikleri:</strong> Mağaza abonelik haklarını doğrulamak için kullanılan dahili kullanıcı kimliği (<code>app_user_id</code>), abonelik durumu (FREE / PRO), günlük AI kullanım sayacı ve cihaz/satın alma tanımlayıcıları.</li>
      </ul>

      <h3>2. Gemini AI Veri İşleme Bilgisi</h3>
      <p>
        Uygulama içinden AI performans analizi veya kişiselleştirilmiş antrenman programı oluşturma talebinde
        bulunduğunuzda, yalnızca son antrenman kayıtlarınız ve seçtiğiniz antrenman tercihleri şifreli HTTPS
        bağlantısı üzerinden <strong>Google Gemini API</strong> servisine iletilir. E-posta adresiniz veya hesap
        kimlik bilgileriniz yapay zekâ istemlerine dahil edilmez.
      </p>

      <h3>3. RevenueCat Abonelik Doğrulaması</h3>
      <p>
        Uygulama içi satın almalar ve otomatik yenilenen PRO abonelikler tamamen <strong>Apple App Store</strong>
        veya <strong>Google Play Store</strong> ödeme altyapısı üzerinden gerçekleştirilir. Abonelik makbuzlarının
        sunucu tarafında doğrulanması ve PRO yetkinizin hesabınızla senkronize edilmesi için
        <strong>RevenueCat</strong> altyapısı kullanılır. IronLog hiçbir zaman kredi kartı veya banka bilgilerinizi
        görmez ve saklamaz.
      </p>

      <h3>4. Veri Güvenliği ve Saklama</h3>
      <p>
        Uygulama ile sunucularımız arasındaki tüm iletişim HTTPS/TLS ile şifrelenir. Verileriniz yalnızca hesabınız
        aktif olduğu sürece saklanır ve üçüncü taraf reklam ağlarına satılmaz veya paylaşılmaz.
      </p>

      <h3>5. Haklarınız ve Kalıcı Hesap Silme</h3>
      <p>
        Hesabınızı ve tüm antrenman kayıtlarınızı dilediğiniz zaman uygulama içinden
        <strong>Profil ve Ayarlar &gt; Hesabı Kalıcı Olarak Sil</strong> adımıyla anında silebilirsiniz.
        Detaylı yönerge için <a href="/delete-account">Hesap Silme sayfasını</a> inceleyebilirsiniz.
      </p>

      <h3>6. İletişim</h3>
      <p>
        Gizlilik politikamız veya kişisel verilerinizle ilgili her türlü soru için bize
        <a href="mailto:{_CONTACT_EMAIL}">{_CONTACT_EMAIL}</a> adresinden ulaşabilirsiniz.
      </p>
    """

    html = _render_legal_page(
        title="Privacy Policy / Gizlilik Politikası",
        subtitle="How IronLog collects, uses, and protects your data.",
        active_path="/privacy",
        en_html=en_html,
        tr_html=tr_html,
    )
    return HTMLResponse(content=html, status_code=200)


@router.get("/terms", response_class=HTMLResponse)
def terms_of_use() -> HTMLResponse:
    en_html = f"""
      <h2>Terms of Use &amp; End User License Agreement (EULA)</h2>
      <p class="meta">Effective Date: {_LAST_UPDATED_EN} &bull; Application: IronLog (com.ironlog.aicoach)</p>
      <p>
        By downloading, accessing, or using the IronLog mobile application, you agree to be bound by these Terms of Use
        and End User License Agreement ("Terms"). If you do not agree, please do not use the application.
      </p>

      <h3>1. Auto-Renewable Subscriptions (IronLog PRO)</h3>
      <p>
        IronLog offers optional auto-renewable PRO subscriptions (Monthly and Yearly plans) that unlock unlimited
        Gemini AI workout analyses and personalized training plans.
      </p>
      <ul>
        <li><strong>Billing:</strong> Payment will be charged to your Apple ID account (App Store) or Google Play account at confirmation of purchase.</li>
        <li><strong>Automatic Renewal:</strong> Subscriptions automatically renew for the same duration and price unless auto-renew is turned off at least <strong>24 hours before the end of the current billing period</strong>.</li>
        <li><strong>Renewal Charge:</strong> Your account will be charged for renewal within 24 hours prior to the end of the current period.</li>
        <li><strong>Managing &amp; Cancelling:</strong> You can manage or cancel your subscription at any time after purchase in your device's <strong>App Store Account Settings</strong> or <strong>Google Play Subscriptions</strong> settings. Cancelling takes effect at the end of the active billing cycle.</li>
        <li><strong>Refunds:</strong> All payments and refund requests are handled exclusively by Apple or Google in accordance with their respective store policies.</li>
      </ul>

      <h3>2. Fair Use Policy (AI Coach Access)</h3>
      <p>
        To prevent automated abuse, spam, and service disruptions and to maintain fast, reliable AI coaching for every
        athlete, IronLog PRO AI features are subject to automated anti-spam cooldown intervals and a generous daily
        fair-use request cap (resetting automatically each UTC day). Normal personal training usage is well within
        these safeguards.
      </p>

      <h3>3. Health &amp; Fitness Disclaimer</h3>
      <div class="callout">
        <strong>Important Medical Disclaimer:</strong> IronLog and its AI Fitness Coach provide general strength
        tracking and informational exercise suggestions only. Content generated by the app or Gemini AI does
        <strong>not</strong> constitute medical advice, diagnosis, or treatment. Always consult a qualified physician
        or healthcare provider before starting a new workout program, lifting heavy weights, or altering your
        training regimen. You exercise at your own risk and are responsible for proper technique and safety.
      </div>

      <h3>4. Acceptable Use &amp; Account Responsibility</h3>
      <p>
        You are responsible for maintaining the confidentiality of your account credentials and for all activity
        conducted under your account. You agree not to misuse, reverse-engineer, or disrupt the service or API.
      </p>

      <h3>5. Limitation of Liability</h3>
      <p>
        To the maximum extent permitted by applicable law, IronLog is provided "as is" without warranties of any kind.
        We are not liable for any physical injury, indirect damages, or data loss resulting from use of the app.
      </p>

      <h3>6. Changes &amp; Contact</h3>
      <p>
        We may update these Terms from time to time. Continued use of IronLog after changes take effect constitutes
        acceptance of the revised Terms. Questions? Contact <a href="mailto:{_CONTACT_EMAIL}">{_CONTACT_EMAIL}</a>.
      </p>
    """

    tr_html = f"""
      <h2>Kullanım Koşulları ve Son Kullanıcı Lisans Sözleşmesi (EULA)</h2>
      <p class="meta">Yürürlük Tarihi: {_LAST_UPDATED_TR} &bull; Uygulama: IronLog (com.ironlog.aicoach)</p>
      <p>
        IronLog mobil uygulamasını indirerek, hesap oluşturarak veya kullanarak bu Kullanım Koşullarını ve
        Son Kullanıcı Lisans Sözleşmesini ("Koşullar") kabul etmiş sayılırsınız.
      </p>

      <h3>1. Otomatik Yenilenen Abonelikler (IronLog PRO)</h3>
      <p>
        IronLog, sınırsız Gemini AI antrenman analizi ve kişisel program oluşturma özellikleri sunan isteğe bağlı
        otomatik yenilenen PRO abonelik paketleri (Aylık ve Yıllık) sunar.
      </p>
      <ul>
        <li><strong>Ücretlendirme:</strong> Satın alma onaylandığında ödeme doğrudan Apple ID (App Store) veya Google Play hesabınızdan tahsil edilir.</li>
        <li><strong>Otomatik Yenileme:</strong> Mevcut fatura döneminin bitiminden <strong>en az 24 saat önce</strong> otomatik yenileme kapatılmadığı sürece abonelik aynı süre ve güncel paket ücretiyle otomatik olarak yenilenir.</li>
        <li><strong>Yenileme Tahsilatı:</strong> Yenileme ücreti, mevcut dönemin bitimine 24 saat kala hesabınıza yansıtılır.</li>
        <li><strong>Yönetim ve İptal:</strong> Aboneliğinizi dilediğiniz zaman cihazınızdaki <strong>App Store Hesap Ayarları</strong> veya <strong>Google Play Abonelikler</strong> bölümünden yönetebilir veya iptal edebilirsiniz. İptal edilen abonelik, aktif dönem sonuna kadar geçerliliğini korur.</li>
        <li><strong>İadeler:</strong> Tüm ödeme ve ücret iadesi talepleri ilgili mağaza politikaları gereği doğrudan Apple veya Google tarafından değerlendirilir.</li>
      </ul>

      <h3>2. Adil Kullanım Politikası (AI Koç Erişimi)</h3>
      <p>
        Otomatik bot/spam saldırılarını önlemek ve tüm üyelerimiz için hızlı, kesintisiz bir yapay zekâ deneyimi
        sunmak amacıyla IronLog PRO AI özellikleri otomatik istek bekleme süresi (spam koruması) ve her UTC günü
        otomatik yenilenen günlük adil kullanım tavanına tabidir. Bireysel antrenman kullanımı bu sınırlar dahilinde
        sorunsuz şekilde karşılanır.
      </p>

      <h3>3. Sağlık ve Antrenman Sorumluluk Reddi</h3>
      <div class="callout">
        <strong>Önemli Sağlık Uyarısı:</strong> IronLog ve Gemini AI Fitness Koçu yalnızca genel spor takibi ve
        bilgilendirme amaçlı antrenman önerileri sunar; hiçbir şekilde <strong>tıbbi tavsiye, teşhis veya tedavi
        niteliği taşımaz</strong>. Yeni bir egzersiz programına başlamadan veya ağırlık antrenmanı yoğunluğunuzu
        artırmadan önce mutlaka bir doktora veya sağlık uzmanına danışınız. Egzersizlerin doğru formda ve güvenli
        biçimde uygulanması tamamen kullanıcının sorumluluğundadır.
      </div>

      <h3>4. Hesap Güvenliği ve Uygun Kullanım</h3>
      <p>
        Hesap giriş bilgilerinizin gizliliğini korumak sizin sorumluluğunuzdadır. Uygulamayı veya arka uç API
        servislerini kötüye kullanmamayı, tersine mühendislik uygulamamayı kabul edersiniz.
      </p>

      <h3>5. Sorumluluğun Sınırlandırılması</h3>
      <p>
        Yürürlükteki yasaların izin verdiği azami ölçüde IronLog "olduğu gibi" sunulmaktadır. Uygulamanın kullanımından
        doğabilecek fiziksel yaralanma, dolaylı zarar veya kesintilerden geliştirici sorumlu tutulamaz.
      </p>

      <h3>6. Güncellemeler ve İletişim</h3>
      <p>
        Bu Koşullar zaman zaman güncellenebilir. Güncellemeler sonrasında uygulamayı kullanmaya devam etmeniz yeni
        koşulları kabul ettiğiniz anlamına gelir. İletişim: <a href="mailto:{_CONTACT_EMAIL}">{_CONTACT_EMAIL}</a>.
      </p>
    """

    html = _render_legal_page(
        title="Terms of Use & EULA / Kullanım Koşulları",
        subtitle="Subscription terms, auto-renewal policy, and fitness disclaimer.",
        active_path="/terms",
        en_html=en_html,
        tr_html=tr_html,
    )
    return HTMLResponse(content=html, status_code=200)


@router.get("/delete-account", response_class=HTMLResponse)
def delete_account_instructions() -> HTMLResponse:
    en_html = f"""
      <h2>Account &amp; Data Deletion Instructions</h2>
      <p class="meta">Application: IronLog (com.ironlog.aicoach)</p>
      <p>
        You have complete control over your IronLog account and personal workout data. You can permanently delete
        your account and all stored records instantly inside the mobile app.
      </p>

      <h3>How to Delete Your Account In-App (Instant)</h3>
      <ol>
        <li>Open the <strong>IronLog</strong> app and sign in to your account.</li>
        <li>Tap the <strong>Profile &amp; Settings</strong> icon in the top-right corner of the home screen.</li>
        <li>Scroll to the <strong>Danger Zone</strong> section at the bottom.</li>
        <li>Tap <strong>Delete Account Permanently</strong> and complete the two-step confirmation dialog.</li>
      </ol>

      <h3>What Data Is Deleted?</h3>
      <ul>
        <li>Your user profile (email address, password hash, subscription status, and AI usage counter).</li>
        <li>All logged workout records and exercise history associated with your account.</li>
      </ul>

      <div class="callout danger">
        <strong>Immediate &amp; Permanent:</strong> Account deletion takes effect immediately on our servers and
        cannot be undone. Please note that deleting your IronLog account does <strong>not</strong> automatically
        cancel an active App Store or Google Play subscription—cancel active subscriptions in your store settings
        to prevent future renewals.
      </div>

      <h3>Need Help Without App Access?</h3>
      <p>
        If you have already uninstalled the app or cannot sign in, email us at
        <a href="mailto:{_CONTACT_EMAIL}?subject=IronLog%20Account%20Deletion%20Request">{_CONTACT_EMAIL}</a>
        from your registered email address with the subject <strong>"Account Deletion Request"</strong>. We will
        verify ownership and permanently erase your account and workout data within 7 business days.
      </p>
    """

    tr_html = f"""
      <h2>Hesap ve Veri Silme Yönergesi</h2>
      <p class="meta">Uygulama: IronLog (com.ironlog.aicoach)</p>
      <p>
        IronLog hesabınız ve tüm antrenman verileriniz üzerinde tam kontrole sahipsiniz. Hesabınızı ve sunucularımızda
        saklanan tüm kayıtlarınızı doğrudan uygulama içinden anında ve kalıcı olarak silebilirsiniz.
      </p>

      <h3>Uygulama İçinden Anında Hesap Silme Adımları</h3>
      <ol>
        <li><strong>IronLog</strong> uygulamasını açın ve hesabınıza giriş yapın.</li>
        <li>Ana ekranın sağ üst köşesindeki <strong>Profil ve Ayarlar</strong> simgesine dokunun.</li>
        <li>Ekranın alt kısmındaki <strong>Tehlikeli Bölge</strong> bölümüne kaydırın.</li>
        <li><strong>Hesabı Kalıcı Olarak Sil</strong> butonuna dokunun ve iki aşamalı onay penceresini tamamlayın.</li>
      </ol>

      <h3>Hangi Veriler Silinir?</h3>
      <ul>
        <li>Kullanıcı hesabınız (e-posta adresiniz, özetlenmiş şifreniz, abonelik durumunuz ve AI kullanım sayacınız).</li>
        <li>Hesabınıza bağlı tüm antrenman kayıtları ve geçmiş egzersiz verileriniz.</li>
      </ul>

      <div class="callout danger">
        <strong>Anında ve Geri Alınamaz İşlem:</strong> Onay verdiğiniz anda hesabınız ve tüm antrenman kayıtlarınız
        sunucularımızdan kalıcı olarak silinir ve geri getirilemez. Hesap silme işlemi aktif bir App Store veya
        Google Play aboneliğini otomatik olarak iptal <strong>etmez</strong>; yeni dönem tahsilatı olmaması için
        aktif aboneliğinizi mağaza ayarlarından ayrıca iptal etmeyi unutmayın.
      </div>

      <h3>Uygulamaya Erişemiyor musunuz?</h3>
      <p>
        Uygulamayı sildiyseniz veya giriş yapamıyorsanız, kayıtlı e-posta adresinizden
        <a href="mailto:{_CONTACT_EMAIL}?subject=IronLog%20Hesap%20Silme%20Talebi">{_CONTACT_EMAIL}</a>
        adresine <strong>"Hesap Silme Talebi"</strong> konu başlığıyla e-posta gönderebilirsiniz. Kimlik doğrulamasının
        ardından tüm verileriniz en geç 7 iş günü içinde kalıcı olarak silinir.
      </p>
    """

    html = _render_legal_page(
        title="Account Deletion / Hesap Silme",
        subtitle="Permanently delete your IronLog account and all workout data.",
        active_path="/delete-account",
        en_html=en_html,
        tr_html=tr_html,
    )
    return HTMLResponse(content=html, status_code=200)
