// ============================================
// Mobile Sidebar Functionality
// ============================================
(function() {
  'use strict';
  
  function initMobileSidebar() {
    console.log('Initializing mobile sidebar...');
    
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const mobileSidebar = document.getElementById('mobileSidebar');
    const mobileSidebarOverlay = document.getElementById('mobileSidebarOverlay');
    const closeSidebarBtn = document.getElementById('closeSidebarBtn');
    
    console.log('Mobile menu elements:', {
      mobileMenuBtn: !!mobileMenuBtn,
      mobileSidebar: !!mobileSidebar,
      mobileSidebarOverlay: !!mobileSidebarOverlay,
      closeSidebarBtn: !!closeSidebarBtn
    });
    
    if (!mobileSidebar || !mobileSidebarOverlay) {
      console.error('Mobile sidebar elements not found in DOM');
      return;
    }
    
    // Open sidebar
    function openSidebar() {
      console.log('Opening sidebar...');
      mobileSidebar.classList.add('open');
      mobileSidebarOverlay.classList.add('show');
      document.body.classList.add('sidebar-open');
    }
    
    // Close sidebar
    function closeSidebar() {
      console.log('Closing sidebar...');
      mobileSidebar.classList.remove('open');
      mobileSidebarOverlay.classList.remove('show');
      document.body.classList.remove('sidebar-open');
    }
    
    // Event listeners
    if (mobileMenuBtn) {
      mobileMenuBtn.addEventListener('click', function(e) {
        console.log('Mobile menu button clicked');
        e.preventDefault();
        e.stopPropagation();
        openSidebar();
      });
      console.log('Mobile menu button listener attached');
    } else {
      console.warn('Mobile menu button not found');
    }
    
    if (closeSidebarBtn) {
      closeSidebarBtn.addEventListener('click', function(e) {
        console.log('Close button clicked');
        e.preventDefault();
        e.stopPropagation();
        closeSidebar();
      });
      console.log('Close sidebar button listener attached');
    }
    
    if (mobileSidebarOverlay) {
      mobileSidebarOverlay.addEventListener('click', function(e) {
        console.log('Overlay clicked');
        e.preventDefault();
        closeSidebar();
      });
      console.log('Overlay listener attached');
    }
    
    // Close sidebar when clicking a link (except external links)
    const sidebarLinks = mobileSidebar.querySelectorAll('a');
    if (sidebarLinks) {
      sidebarLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
          // Don't close if it's opening a new tab or external link
          if (!this.target || this.target === '_self') {
            setTimeout(closeSidebar, 200);
          }
        });
      });
      console.log('Sidebar links listeners attached:', sidebarLinks.length);
    }
    
    // Close sidebar on ESC key
    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' && mobileSidebar.classList.contains('open')) {
        closeSidebar();
      }
    });
    
    // Highlight active page in sidebar
    const currentPath = window.location.pathname;
    if (sidebarLinks) {
      sidebarLinks.forEach(function(link) {
        const href = link.getAttribute('href');
        if (href === currentPath || (currentPath !== '/' && href !== '/' && currentPath.startsWith(href))) {
          link.classList.add('active');
        }
      });
    }
    
    console.log('Mobile sidebar initialized successfully');
  }
  
  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initMobileSidebar);
    console.log('Waiting for DOMContentLoaded...');
  } else {
    console.log('DOM already loaded, initializing immediately...');
    initMobileSidebar();
  }
})();
