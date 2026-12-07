export function Footer() {
  const year = new Date().getFullYear()

  return (
    <footer className="site-footer">
      <div className="container footer-inner">
        <div>
          <div className="brand small">MC</div>
          <p className="muted">Muthupandi C</p>
          <p className="muted">Software Developer</p>
        </div>

        <div>
          <h3>Navigate</h3>
          <ul className="footer-list">
            <li><a href="/about">About</a></li>
            <li><a href="/projects">Projects</a></li>
            <li><a href="/contact">Contact</a></li>
          </ul>
        </div>

        <div>
          <h3>Contact</h3>
          <ul className="footer-list">
            <li><a href="mailto:cmuthupandi302@gmail.com">cmuthupandi302@gmail.com</a></li>
            <li><a href="tel:+918015899931">+91 8015899931</a></li>
            <li><span>Sivakasi, Tamil Nadu, India</span></li>
          </ul>
        </div>
      </div>
      <div className="container footer-bottom">
        <span>© {year} Muthupandi C</span>
        <a href="/resume.pdf">Resume</a>
      </div>
    </footer>
  )
}
