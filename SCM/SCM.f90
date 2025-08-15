PROGRAM SCM

   USE kinds

   USE minpack_module

   USE quadpack_mod 

   IMPLICIT NONE

   ! --------------------------------------- Basic Physical Parameters ------------------------------------------- !
   REAL(wp),     PARAMETER :: pi = 3.1415927
   REAL(wp),     PARAMETER :: g=9.81
   REAL(wp),     PARAMETER :: kappa=0.4
   REAL(wp),     PARAMETER :: nu=1.4E-5
   REAL(wp),     PARAMETER :: minv=1.0E-6
   REAL(wp),     PARAMETER :: maxv=1.0E6

   ! ------------------------------------------------- INPUT ----------------------------------------------------- !
   ! Discretization
   INTEGER(iwp), PARAMETER :: nt=10000, nz=160
   REAL(wp),     PARAMETER :: dt=4.0
   REAL(wp),     PARAMETER :: dz0=2.0, gr=1.024, dz_max=16.0 !dz0=4.0, gr=1.02, dz_max=16.0

   ! Timestep interval for output
   INTEGER(iwp), PARAMETER :: odt=100

   ! ABL parameters
   LOGICAL,      PARAMETER :: turb=.TRUE.
   COMPLEX(wp),  PARAMETER :: gw=(4.0,0.0), ws0=(0.0,0.0)
   REAL(wp),     PARAMETER :: f=1.0e-4, cu=2.0
   REAL(wp)                :: z_0=0.0002, z_e=0.0002

   ! Parameterization of wave-induced momentum
   LOGICAL,      PARAMETER :: wave_para=.TRUE.
   INTEGER(iwp), PARAMETER :: omgn=101            ! bin number of wave spectrum
   INTEGER(iwp), PARAMETER :: wdrn=25             ! bin number of directional spectrum
   INTEGER(iwp), PARAMETER :: dczitgn=1001
   REAL(wp),     PARAMETER :: omg_st=1.0e-2, omg_en=50.0
   REAL(wp),     PARAMETER :: wdr_st=0.0, wdr_en=2.0*pi
   REAL(wp),     PARAMETER :: alphacha=0.012
   REAL(wp),     PARAMETER :: wa=2.0, wn=0.0491, beta=-0.02
   REAL(wp),     PARAMETER :: dcc=2.0
   REAL(wp),     PARAMETER :: swdr=270.0
   REAL(wp),     PARAMETER :: fetch=1.0e5
   REAL(wp),     PARAMETER :: dns_wm10=15.0
   REAL(wp)                :: cbeta=32.0
   REAL(wp)                :: ttr=0.9
   CHARACTER (LEN=20)      :: wave_mode = 'irregular'

   ! top boundary condition for wind speed
   CHARACTER (LEN=20)      :: bc_uv_t = 'neumann' ! Neumann condition may lead to unstability,
   ! which can be cured by Rayleigh damping

   ! Rayleigh damping
   REAL(wp),     PARAMETER :: rdh=300.0
   REAL(wp),     PARAMETER :: rdf=0.0001

   ! OUTPUT
   CHARACTER(LEN=128) :: filename = "/scratch/projects/paper2/data/scm/test.txt"

   ! ------------------------------------------------------------------------------------------------------------- !

   ! Imaginary unit
   COMPLEX(wp), PARAMETER :: I=(0,1)

   ! Arrays
   REAL(wp), PARAMETER                     :: z_mo=dz0/2.0
   REAL(wp)                                :: us=0.1
   REAL(wp)                                :: usl=0.1
   REAL(wp)                                :: usp=0.1               ! Prediction of us for next step
   REAL(wp)                                :: usalpha=0.8           ! Relaxation factor for us to enhance stability
                                                                    ! larger value more stable
   REAL(wp)                                :: ratio=0.75
   REAL(wp)                                :: omg_c=0.5
   REAL(wp)                                :: swdrl=0.0
   COMPLEX(wp)                             :: ws10=(0.0, 0.0)
   REAL(wp)                                :: wd10=0.0
   COMPLEX(wp)                             :: ws10_sw=(0.0, 0.0)
   REAL(wp)                                :: wd10_sw=0.0
   COMPLEX(wp), ALLOCATABLE, DIMENSION(:)  :: ws, tt, tw, ttot
   REAL(wp), ALLOCATABLE, DIMENSION(:)     :: km
   REAL(wp), ALLOCATABLE, DIMENSION(:)     :: dz, z, zw, zcfl
   REAL(wp), ALLOCATABLE, DIMENSION(:)     :: omg, wspc, wdr, dspc
   REAL(wp), ALLOCATABLE, DIMENSION(:)     :: sjw, dnl, dns
   REAL(wp)                                :: wa_s, wn_s, spv_s
   REAL(wp), ALLOCATABLE, DIMENSION(:)     :: tswx, tswy, twx_cfl, twy_cfl

   ! Solver
   COMPLEX(wp), ALLOCATABLE, DIMENSION(:) :: a, b, c, r
   COMPLEX(wp), ALLOCATABLE, DIMENSION(:) :: a_, b_, r_

   ! Index
   INTEGER(iwp) :: t, k

   ! Iteration
   INTEGER(iwp)            :: n
   REAL(wp)                :: betag, betad
   REAL(wp)                :: twwx, twwy
   REAL(wp)                :: ttbx, ttby
   REAL(wp)                :: tlcx, tlcy
   REAL(wp)                :: ttotx, ttoty
   REAL(wp)                :: lnzz

   ! Other variables
   INTEGER(iwp)   :: ind10d, ind10u
   REAL(wp)       :: diff, diff_min

   ! I/O
   CHARACTER(LEN=30) :: zfmt, rfmt, cfmt

   ! Initialization for hybrd1 method to calculate ttot
   swdrl   =  ( 270.0 - swdr ) * pi / 180.0
   ttotx   =  us**2.0
   ttoty   =  0.0
   twwx    =  0.0
   twwy    =  0.0
   ttbx    =  ttotx - twwx
   ttby    =  ttoty - twwy

   ! Build the grid
   IF (ALLOCATED(dz))      DEALLOCATE(dz);      ALLOCATE( dz(0:nz+1) )
   IF (ALLOCATED(z))       DEALLOCATE(z);       ALLOCATE( z(0:nz+1) )
   IF (ALLOCATED(zw))      DEALLOCATE(zw);      ALLOCATE( zw(0:nz+1) )
   IF (ALLOCATED(zcfl))    DEALLOCATE(zcfl);    ALLOCATE( zcfl(0:dczitgn-1) )
   
   dz(0) = 0.0
   z(0) = 0.0
   zw(0) = 0.0

   dz(1) = dz0
   z(1) = dz0 / 2.0
   zw(1) = dz0

   DO k = 2, nz+1
      dz(k) = dz(k-1) * gr
      IF ( dz(k) > dz_max ) THEN
         dz(k) = dz_max
      ENDIF
      z(k) = z(k-1) + (dz(k-1) + dz(k)) / 2.0
      zw(k) = zw(k-1) + dz(k)
   ENDDO

   DO k = 0, nz+1
      !write(*,*) "k: ", k, " z(k): ", z(k)
   ENDDO
   !stop

   ! Find the index of the two height levels cloest to 10m
   ind10d = 0
   diff_min = ABS(z(0) - 10.0)
   DO k = 1, nz+1
      IF ( z(k) <= 10.0 ) THEN
         diff = ABS(z(k) - 10.0)
         IF ( diff < diff_min ) THEN
            diff_min = diff
            ind10d = k
         ENDIF
      ENDIF
   ENDDO
   ind10u = ind10d + 1

   ! Initialize the arrays
   IF (ALLOCATED(ws))       DEALLOCATE(ws);       ALLOCATE( ws(0:nz+1) )
   IF (ALLOCATED(km))       DEALLOCATE(km);       ALLOCATE( km(0:nz+1) )
   IF (ALLOCATED(tt))       DEALLOCATE(tt);       ALLOCATE( tt(0:nz+1) )
   IF (ALLOCATED(tw))       DEALLOCATE(tw);       ALLOCATE( tw(0:nz+1) )
   IF (ALLOCATED(ttot))     DEALLOCATE(ttot);     ALLOCATE( ttot(0:nz+1) )
   IF (ALLOCATED(twx_cfl))  DEALLOCATE(twx_cfl);  ALLOCATE( twx_cfl(0:dczitgn-1) )
   IF (ALLOCATED(twy_cfl))  DEALLOCATE(twy_cfl);  ALLOCATE( twy_cfl(0:dczitgn-1) )

   IF ( wave_mode == 'irregular' ) THEN
      IF (ALLOCATED(omg))    DEALLOCATE(omg);   ALLOCATE( omg(0:omgn-1) )
      IF (ALLOCATED(wspc))   DEALLOCATE(wspc);  ALLOCATE( wspc(0:omgn-1) )

      IF (ALLOCATED(wdr))    DEALLOCATE(wdr);   ALLOCATE( wdr(0:wdrn-1) )
      IF (ALLOCATED(dspc))   DEALLOCATE(dspc);  ALLOCATE( dspc(0:wdrn-1) )

      IF (ALLOCATED(tswx))    DEALLOCATE(tswx);   ALLOCATE( tswx(0:omgn-1) )
      IF (ALLOCATED(tswy))    DEALLOCATE(tswy);   ALLOCATE( tswy(0:omgn-1) )

      CALL geomspace(omg_st, omg_en, omgn, omg)
      CALL linspace(wdr_st, wdr_en, wdrn, wdr)
   ENDIF

   !ws = CMPLX(0.0, 0.0)
   ws = gw
   ws(0) = CMPLX(0.0, 0.0)

   CALL calc_ws10
   !omg_c = g/ABS(ws10)

   IF ( wave_para ) THEN
      IF ( wave_mode == 'irregular' ) THEN
         CALL wspc_dns(omg, wspc, dns_wm10)
         CALL dspc_cos2(wdr-swdrl, dspc)
         CALL wspc_para(omg, wspc)
      ENDIF
      z_0 = alphacha * us**2.0 / g
      z_e = 0.1*nu/us + z_0
      !z_e = z_0 / SQRT(1.0 - ratio)
      CALL geomspace(z_e, 10.0_wp, dczitgn, zcfl)
      CALL calc_mfl_sw
      IF ( wave_mode == 'irregular' ) THEN
         CALL calc_tw
      ENDIF
      CALL calc_ws10_sw
   ENDIF

   CALL calc_us
   CALL calc_surface_fluxes

   tlcx = ttotx -  REAL(tw(0))
   tlcy = ttoty - AIMAG(tw(0))

   usl  = SQRT(SQRT(tlcx**2.0 + tlcy**2.0))

   ttbx = tlcx - twwx
   ttby = tlcy - twwy

   ratio = SQRT(ttbx**2.0 + ttby**2.0) / usl**2.0  

   write(*,*) "--- summary start ---"
   write(*,*) "t: ", t*dt
   write(*,*) "ws10: ", ws10, " uv10_sw: ", ws10_sw
   write(*,*) "z_0: ", z_0, " z_e: ", z_e
   write(*,*) "us: ", us, " usl: ", usl, " ratio: ", ratio
   write(*,*) "twwx: ", twwx, " ttbx: ", ttbx, " tswx: ",  REAL(tw(0)), " ttotx: ", ttotx, " tlx: ", tlcx
   write(*,*) "twwy: ", twwy, " ttby: ", ttby, " tswy: ", AIMAG(tw(0)), " ttoty: ", ttoty, " tly: ", tlcy
   write(*,*) "--- summary stop ---"

   !write(*,*) "stop!"; stop

   km = 0.0

   IF ( turb ) THEN
      tt = CMPLX(0.0, 0.0)
      tt(0) = CMPLX(tlcx, tlcy)
   ELSE
      write(*,*) "here!"
      tt = CMPLX(0.0, 0.0)
      tw = CMPLX(0.0, 0.0)
   ENDIF


   IF (ALLOCATED(a))  DEALLOCATE(a);  ALLOCATE( a(1:nz+1) )
   IF (ALLOCATED(b))  DEALLOCATE(b);  ALLOCATE( b(1:nz+1) )
   IF (ALLOCATED(c))  DEALLOCATE(c);  ALLOCATE( c(1:nz+1) )
   IF (ALLOCATED(r))  DEALLOCATE(r);  ALLOCATE( r(1:nz+1) )
   IF (ALLOCATED(a_)) DEALLOCATE(a_); ALLOCATE( a_(1:nz+1) )
   IF (ALLOCATED(b_)) DEALLOCATE(b_); ALLOCATE( b_(1:nz+1) )
   IF (ALLOCATED(r_)) DEALLOCATE(r_); ALLOCATE( r_(1:nz+1) )


   ! Open a file for output
   OPEN (UNIT=1, FILE=filename, ACTION="WRITE", STATUS="REPLACE")
   WRITE(zfmt,'(A,I6,A)') '(',nz+1,'(F8.2,1X))'
   WRITE(rfmt,'(A,I6,A)') '(',nz+1,'(1X,F16.6))'
   WRITE(cfmt,'(A,I6,A)') '(',(nz+1)*2,'(1X,F16.6))' 

   ! Output discretization parameter
   WRITE(1,zfmt) (z(k),  k=0,nz) ! The first line is z coordinates in grid center (for ws)
   WRITE(1,zfmt) (zw(k), k=0,nz) ! The second line is z coordinates at grid bottom (for km and tt)

   ! Time advancing
   t = 0
   DO WHILE ( t .LE. nt )

      ! Timestep and wind speed are outputed from the second line
      IF ( MOD(t,odt) == 0 ) THEN
         WRITE(1, '(F10.2)') t*dt
         WRITE(1, '(F10.2)') z_0
         WRITE(1, '(F10.2)') us     
         WRITE(1, cfmt)  (ws(k), k=0,nz)
         WRITE(1, rfmt)  (km(k), k=0,nz)
         WRITE(1, cfmt)  (tt(k), k=0,nz)
         WRITE(1, cfmt)  (tw(k), k=0,nz)
      ENDIF
   
      t = t + 1
      !write(*,*) "t: ", t*dt
   
      b(1) = 1.0 + dt*I*f + 2.0*dt/dz(1)*km(1)/(dz(2) + dz(1))
      c(1) = CMPLX(-2.0*dt/dz(1)*km(1)/(dz(2) + dz(1)), 0.0)
      ! Assume that the surface stress is equal to that at the center of the first grid
      r(1) = ws(1) + dt*(I*f*gw - tt(0)/dz(1) + (tw(1)-tw(0))/dz(1))
      DO k = 2, nz
         a(k) = CMPLX(-2.0*dt/dz(k) * km(k-1)/(dz(k-1) + dz(k)), 0.0)
         b(k) = CMPLX(2.0*dt/dz(k) * (km(k)/(dz(k+1) + dz(k)) + km(k-1)/(dz(k-1) + dz(k))), 0)  &
              + dt*I*f + 1.0
         c(k) = CMPLX(-2.0*dt/dz(k) * km(k)/(dz(k+1) + dz(k)), 0.0)
         IF ( z(k) > rdh ) THEN
            r(k) = ws(k) + dt*(I*f*gw + (tw(k+1)-tw(k))/dz(k)) - rdf*(ws(k) - gw)
         ELSE
            r(k) = ws(k) + dt*(I*f*gw + (tw(k+1)-tw(k))/dz(k))
         ENDIF
      ENDDO
      IF ( bc_uv_t == 'dirichlet' ) THEN
         a(nz+1) = CMPLX( 0.0, 0.0)
         b(nz+1) = CMPLX( 1.0, 0.0)
         r(nz+1) = gw
      ELSEIF ( bc_uv_t == 'neumann' ) THEN
         a(nz+1) = CMPLX(-1.0, 0.0)
         b(nz+1) = CMPLX( 1.0, 0.0)
         r(nz+1) = CMPLX( 0.0, 0.0)
      ELSE
         WRITE(*,*) "Wrong top boundary condition."
         !STOP
      ENDIF
   
      b_(1) = b(1)
      r_(1) = r(1)
      DO k = 2, nz+1
         a_(k) = a(k)/b_(k-1)
         b_(k) = b(k) - a_(k)*c(k-1)
         r_(k) = r(k) - a_(k)*r_(k-1)
      ENDDO
   
      ws(nz+1) = r_(nz+1)/b_(nz+1)
      DO k = nz, 1, -1
         ws(k) = (r_(k) - c(k)*ws(k+1))/b_(k)
         !write(*,*) "k: ", k, "ws(k): ", ws(k), " r_(k): ", r_(k), " c(k): ", c(k), " b_(k): ", b_(k)
      ENDDO

      CALL calc_ws10
      !omg_c = g/ABS(ws10)

      IF ( wave_para ) THEN
         IF ( wave_mode == 'irregular' ) THEN
            CALL wspc_dns(omg, wspc, dns_wm10)
            CALL dspc_cos2(wdr-swdrl, dspc)
            CALL wspc_para(omg, wspc)
         ENDIF
         z_0 = alphacha * us**2.0 / g
         z_e = 0.1*nu/us + z_0
         !z_e = z_0 / SQRT(1.0 - ratio)
         CALL geomspace(z_e, 10.0_wp, dczitgn, zcfl)
         CALL calc_mfl_sw
         IF ( wave_mode == 'irregular' ) THEN
            CALL calc_tw
         ENDIF
         CALL calc_ws10_sw
      ENDIF

      CALL calc_us
      CALL calc_surface_fluxes   

      tlcx = ttotx -  REAL(tw(0))
      tlcy = ttoty - AIMAG(tw(0))

      usl  = SQRT(SQRT(tlcx**2.0 + tlcy**2.0))

      ttbx = tlcx - twwx
      ttby = tlcy - twwy

      ratio = SQRT(ttbx**2.0 + ttby**2.0) / usl**2.0

      IF ( turb ) THEN
         ! Compute km and turbulent stress
         tt(0) = CMPLX(tlcx, tlcy)
         DO k = 1, nz
            !km(k) = kappa**2.0 * zw(k)**2.0 * ABS(ws(k+1) - ws(k))/(dz(k+1) + dz(k))*2.0
            km(k) = (1.0/(1.0/kappa/zw(k) + cu*f/kappa/us))**2.0 * ABS(ws(k+1) - ws(k))/(dz(k+1) + dz(k))*2.0 * 0.02
            tt(k) = km(k) * (ws(k+1) - ws(k))/(dz(k+1) + dz(k))*2.0
         ENDDO
      ENDIF
     
      write(*,*) "--- summary start ---"
      write(*,*) "t: ", t*dt
      write(*,*) "ws10: ", ws10, " uv10_sw: ", ws10_sw
      write(*,*) "z_0: ", z_0, " z_e: ", z_e
      write(*,*) "us: ", us, " usl: ", usl, " ratio: ", ratio
      write(*,*) "twwx: ", twwx, " ttbx: ", ttbx, " tswx: ",  REAL(tw(0)), " ttotx: ", ttotx, " tlx: ", tlcx
      write(*,*) "twwy: ", twwy, " ttby: ", ttby, " tswy: ", AIMAG(tw(0)), " ttoty: ", ttoty, " tly: ", tlcy
      write(*,*) "--- summary stop ---"

      IF ( ttotx /= ttotx .OR. ABS(ttotx) > 10.0 ) THEN
         STOP
      ENDIF
   ENDDO

   ! Close file
   CLOSE(1)

CONTAINS

   SUBROUTINE linspace(v0, v1, n, varr)

      IMPLICIT NONE

      INTEGER(iwp), INTENT(IN)                 :: n
      REAL(wp), INTENT(IN)                     :: v0, v1
      REAL(wp), DIMENSION(0:n-1), INTENT(OUT)  :: varr
      INTEGER(iwp)                             :: i
      REAL(wp)                                 :: step

      step = (v1 - v0) / (n - 1)

      DO i = 0, n-1
      varr(i) = v0 + i * step
      ENDDO

   END SUBROUTINE linspace

   SUBROUTINE geomspace(v0, v1, n, varr)

      IMPLICIT NONE

      INTEGER(iwp), INTENT(IN)                 :: n
      REAL(wp), INTENT(IN)                     :: v0, v1
      REAL(wp), DIMENSION(0:n-1), INTENT(OUT)  :: varr
      INTEGER(iwp)                             :: i
      REAL(wp)                                 :: log_v0, log_v1, step

      log_v0 = LOG10(v0)
      log_v1 = LOG10(v1)
      step = (log_v1 - log_v0) / (n - 1)

      DO i = 0, n-1
      varr(i) = 10**(log_v0 + i * step)
      ENDDO

   END SUBROUTINE geomspace

   SUBROUTINE wspc_para(omg, wspc)

      IMPLICIT NONE

      REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
      REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: wspc

      INTEGER(iwp) :: k

      REAL(wp) :: y1, y2
      REAL(wp) :: m0, m1, m2

      m0 = 0.0; m1 = 0.0; m2 = 0.0
      DO k = 0, omgn-2
         y1 = wspc(k)
         y2 = wspc(k+1)
         m0 = m0  + 0.5 * (y1+y2) * (omg(k+1)-omg(k))
         y1 = wspc(k)   * omg(k)
         y2 = wspc(k+1) * omg(k+1)
         m1 = m1  + 0.5 * (y1+y2) * (omg(k+1)-omg(k))
         y1 = wspc(k)   * omg(k)**2.0
         y2 = wspc(k+1) * omg(k+1)**2.0
         m2 = m2  + 0.5 * (y1+y2) * (omg(k+1)-omg(k))
      ENDDO
      wa_s  = 2.0*SQRT(m0)
      wn_s  = (m1/m0)**2.0/g
      spv_s = SQRT(2.0*m2/m0)*wa_s 

      write(*,*) "omg_c: ", omg_c, " As: ", wa_s, " kg: ", wn_s, " spv_s: ", spv_s
   END SUBROUTINE wspc_para

   SUBROUTINE calc_ws10

      IMPLICIT NONE

      REAL(wp) :: u10, v10

      u10 = REAL(ws(ind10d))  + REAL(ws(ind10u)  - ws(ind10d)) * (10.0 - z(ind10d)) / (z(ind10u) - z(ind10d))
      v10 = AIMAG(ws(ind10d)) + AIMAG(ws(ind10u) - ws(ind10d)) * (10.0 - z(ind10d)) / (z(ind10u) - z(ind10d))

      ws10 = CMPLX(u10, v10)
      wd10 = ATAN2(v10, u10)
      
      write(*,*) "u10: ", u10, " v10: ", v10

   END SUBROUTINE calc_ws10

   SUBROUTINE calc_ws10_sw

      IMPLICIT NONE

      INTEGER(iwp) :: i
      REAL(wp) :: dczitgx, dczitgy
      REAL(wp) :: u10_sw, v10_sw

      dczitgx = 0.0; dczitgy = 0.0
      DO i = 0, dczitgn-2
         dczitgx = dczitgx + 0.5 * ( twx_cfl(i)/zcfl(i) + twx_cfl(i+1)/zcfl(i+1) ) &
                                 * ( zcfl(i+1) - zcfl(i) )
         dczitgy = dczitgy + 0.5 * ( twy_cfl(i)/zcfl(i) + twy_cfl(i+1)/zcfl(i+1) ) &
                                 * ( zcfl(i+1) - zcfl(i) )
      ENDDO

      u10_sw = - dczitgx/kappa/us
      v10_sw = - dczitgy/kappa/us

      ws10_sw = CMPLX(u10_sw, v10_sw)
      wd10_sw = ATAN2(v10_sw, u10_sw)

      !write(*,*) "u10_sw: ", u10_sw, " v10_sw:", v10_sw, " tswx: ", REAL(tw(0)), " us: ", us

   END SUBROUTINE calc_ws10_sw

   SUBROUTINE calc_us

      IMPLICIT NONE

      IF ( wave_para ) THEN
         usp = kappa * ABS( ws10 - ws10_sw ) / LOG(10.0_wp/z_e)
         !write(*,*) "us: ", us, " dws10: ", ABS( ws10 - ws10_sw ), " LOG: ", LOG(10.0_wp/z_e)
      ELSE
         usp = kappa * ABS( ws10 ) / LOG(10.0_wp/z_0)
      ENDIF

      us = us * usalpha + usp * (1.0_wp-usalpha)

   END SUBROUTINE calc_us

   SUBROUTINE calc_surface_fluxes

      IMPLICIT NONE

      IF ( wave_para ) THEN
         ttotx = kappa * us * REAL( ws10 - ws10_sw) / LOG(10.0_wp/z_e)
         ttoty = kappa * us * AIMAG(ws10 - ws10_sw) / LOG(10.0_wp/z_e)
      ELSE
         ttotx = kappa * us * REAL( ws10 ) / LOG(10.0_wp/z_0)
         ttoty = kappa * us * AIMAG(ws10 ) / LOG(10.0_wp/z_0)
      ENDIF

      write(*,*) "ttotx: ", ttotx, " ttoty: ", ttoty

   END SUBROUTINE calc_surface_fluxes

   SUBROUTINE calc_mfl_sw

      IMPLICIT NONE

      INTEGER(iwp) :: i, j, k

      REAL(wp) :: y1, y2
      REAL(wp) :: lgl
      REAL(wp) :: f_e
      REAL(wp) :: omg1
      REAL(wp) :: omg2
      REAL(wp) :: domg
      REAL(wp) :: cosw
      REAL(wp) :: sinw
      REAL(wp) :: cos1
      REAL(wp) :: cos2
      REAL(wp) :: dwdr

      IF ( wave_mode == 'regular' ) THEN
         tw      = CMPLX( 0.5_wp * beta * SQRT(wn * g) * wa**2.0_wp * COS(swdrl)   &
                                                       * EXP( -dcc * wn * zw ),    &
                          0.5_wp * beta * SQRT(wn * g) * wa**2.0_wp * SIN(swdrl)   &
                                                      * EXP( -dcc * wn * zw )   )
         twx_cfl = 0.5_wp * beta * SQRT(wn * g) * wa**2.0_wp * COS(swdrl)          &
                                                * EXP( -dcc * wn * zcfl )
         twy_cfl = 0.5_wp * beta * SQRT(wn * g) * wa**2.0_wp * SIN(swdrl)          &
                                                * EXP( -dcc * wn * zcfl )
      ELSEIF ( wave_mode == 'irregular' ) THEN
         twwx = 0.0; twwy = 0.0
         tswx = 0.0; tswy = 0.0
         DO i = 0, omgn-2
            omg1 = omg(i)
            omg2 = omg(i+1)
            domg = omg2 - omg1
            !CALL dc(omg1**2.0/g)
            DO j = 0, wdrn-2
               dwdr  = wdr(j+1) - wdr(j)
               cosw  = COS(wdr(j))
               sinw  = SIN(wdr(j))
               cos1  = COS(wdr(i))*COS(wd10) + SIN(wdr(i))*SIN(wd10)
               cos2  = cos1**2.0
               omg_c = g/ABS(ws10)/cos1
               IF ( omg_c <= 0.0 .OR. omg(i) <= omg_c ) THEN
                  f_e     = 0.8*(0.008+(0.015-0.018*cos1)*us/spv_s)
                  betad   = -16.0*f_e*omg1**2.0*spv_s/9.81
                  !betad   = -30.0 * omg(i) * (us*omg(i)/g)**2.0
                  y1      = betad * wspc(i) * omg1 * dspc(j)
                  betad   = -16.0*f_e*omg2**2.0*spv_s/9.81
                  !betad   = -30.0 * omg(i) * (us*omg(i)/g)**2.0
                  y2      = betad * wspc(i+1) * omg2 * dspc(j+1)

                  tswx(i) = tswx(i) + 0.5 * (y1+y2) * domg * dwdr * cosw
                  tswy(i) = tswy(i) + 0.5 * (y1+y2) * domg * dwdr * sinw
               ELSE
                  lgl = MIN(LOG(omg1**2.0/g*z_e) + kappa/(us/g*omg1)*cos1, -3.0_wp) ! assume tww aligns with U10
                  cbeta = MIN(1.2/kappa**2.0*EXP(lgl)*lgl**10.0, 100.0)
                  !cbeta = 32.0
                  betag = cbeta * omg1 * (us*omg1/g)**2.0
                  y1    = betag * wspc(i) * omg1 * dspc(j)
                  lgl = MIN(LOG(omg2**2.0/g*z_e) + kappa/(us/g*omg2)*cos1, -3.0_wp)
                  cbeta = MIN(1.2/kappa**2.0*EXP(lgl)*lgl**10.0, 100.0)
                  !cbeta = 32.0
                  betag = cbeta * omg(i+1) * (us*omg2/g)**2.0
                  y2    = betag * wspc(i+1) * omg2 * dspc(j+1)
                  twwx  = twwx + 0.5 * (y1+y2) * domg * dwdr * cos2 * cosw
                  twwy  = twwy + 0.5 * (y1+y2) * domg * dwdr * cos2 * sinw
               ENDIF
               !write(*,*) "omg: ", omg(i), " lgl: ",lgl , "cbeta: ", cbeta
            ENDDO
         ENDDO
      ELSE
         WRITE(*,*) "Wrong wave mode."
      ENDIF

      write(*,*) "twwx: ", twwx, " twwy: ", twwy, " tsw: ", tw(0)

   END SUBROUTINE calc_mfl_sw

   SUBROUTINE calc_tw

      IMPLICIT NONE

      INTEGER(iwp)  :: i

      tw = CMPLX(0.0, 0.0)
      twx_cfl = 0.0; twy_cfl = 0.0;
      DO i = 0, omgn-2
         tw = tw + CMPLX(tswx(i), tswy(i)) * EXP( -dcc * omg(i)**2.0/g * zw )
         twx_cfl = twx_cfl + tswx(i) * EXP( -dcc * omg(i)**2.0/g * zcfl )
         twy_cfl = twy_cfl + tswy(i) * EXP( -dcc * omg(i)**2.0/g * zcfl )
      ENDDO

   END SUBROUTINE calc_tw

   SUBROUTINE wspc_jw(omg, sjw)

      IMPLICIT NONE
   
      REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
      REAL(wp), DIMENSION(0:omgn-1), INTENT(OUT) :: sjw
   
      INTEGER(iwp)  :: i
   
      REAL(wp)      :: alp
      REAL(wp)      :: omg_p
      REAL(wp)      :: r
      REAL(wp)      :: sjw_fmax
   
      alp   = 0.076*(ABS(ws10)**2.0/fetch/g)**0.22
      omg_p = 22.0*(g**2.0/ABS(ws10)/fetch)**0.333333
   
      !write(*,*) "u10: ", ABS(ws10)
   
      r = EXP( -(1.5*omg_p)**2.0 / (2.0*0.07**2.0*omg_p**2.0) )
      sjw_fmax = alp * g**2.0 * (2.5*omg_p)**(-5.0) * EXP(-1.25*0.4**4.0) * 3.3**r
   
      DO i = 0, omgn-1
         IF ( omg(i) <= omg_p  ) THEN
            r = EXP( -(omg(i)-omg_p)**2.0 / (2.0*0.07**2.0*omg_p**2.0) )
            sjw(i) = alp * g**2.0 * omg(i)**(-5.0) * EXP(-1.25*(omg_p/omg(i))**4.0) * 3.3**r
         ELSEIF ( omg(i) <= 2.5*omg_p ) THEN
            r = EXP( -(omg(i)-omg_p)**2.0 / (2.0*0.09**2.0*omg_p**2.0) )
            sjw(i) = alp * g**2.0 * omg(i)**(-5.0) * EXP(-1.25*(omg_p/omg(i))**4.0) * 3.3**r
         ELSE
            sjw(i) = sjw_fmax * (omg(i)/2.5/omg_p)**(-5.0) 
         ENDIF
      ENDDO

   END SUBROUTINE wspc_jw

   SUBROUTINE wspc_dnl(omg, dnl)
   
      IMPLICIT NONE
   
      REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
      REAL(wp), DIMENSION(0:omgn-1), INTENT(OUT) :: dnl
   
      INTEGER(iwp)  :: i
   
      REAL(wp)      :: alp
      REAL(wp)      :: sgm
      REAL(wp)      :: gma
      REAL(wp)      :: dage=1.0/1.20
      REAL(wp)      :: omg_p
      REAL(wp)      :: r
      REAL(wp)      :: dnl_fmax
   
      alp   = 0.006*dage**0.55
      gma   = 1.7 + 6.0*LOG(dage)
      sgm   = 0.08*(1.0 + 4.0/dage**3.0)
      omg_p = 9.81/ABS(ws10)*dage
   
      r = EXP( -(1.5*omg_p)**2.0 / (2.0*sgm**2.0*omg_p**2.0) )
      dnl_fmax = alp * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * EXP(-0.4**4.0) * gma**r
   
      DO i = 0, omgn-1
         IF ( omg(i) <= 2.5*omg_p ) THEN
            r = EXP( -(omg(i)-omg_p)**2.0 / (2.0*sgm**2.0*omg_p**2.0) )
            dnl(i) = alp * g**2.0 * omg(i)**(-4.0) / omg_p * EXP(-(omg_p/omg(i))**4.0) * gma**r
         ELSE
            dnl(i) = dnl_fmax * (omg(i)/2.5/omg_p)**(-5.0)
         ENDIF
      ENDDO
   
   END SUBROUTINE wspc_dnl
   
   SUBROUTINE wspc_dns(omg, dns, us10)
   
      IMPLICIT NONE
   
      REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
      REAL(wp), DIMENSION(0:omgn-1), INTENT(OUT) :: dns
      REAL(wp), INTENT(IN)                       :: us10

      INTEGER(iwp)  :: i
   
      REAL(wp)      :: alp
      REAL(wp)      :: sgm
      REAL(wp)      :: gma
      REAL(wp)      :: dage=1.0/1.2
      REAL(wp)      :: omg_p
      REAL(wp)      :: r
      REAL(wp)      :: dns_fmax
   
      alp   = 0.006*dage**0.55
      gma   = 1.7 + 6.0*LOG(dage)
      sgm   = 0.08*(1.0 + 4.0*dage**3.0)
      omg_p = 9.81/us10*dage
   
      r = EXP( -(1.5*omg_p)**2.0 / (2.0*sgm**2.0*omg_p**2.0) )
      dns_fmax = alp * g**2.0 * (2.5*omg_p)**(-4.0) / omg_p * EXP(-0.4**4.0) * gma**r * EXP(-0.01*(2.5*omg_p)**3.0)
   
      DO i = 0, omgn-1
         IF ( omg(i) <= 2.5*omg_p ) THEN
            r = EXP( -(omg(i)-omg_p)**2.0 / (2.0*sgm**2.0*omg_p**2.0) )
            dns(i) = alp * g**2.0 * omg(i)**(-4.0) / omg_p * EXP(-(omg_p/omg(i))**4.0) * gma**r * EXP(-0.01*omg(i)**3.0)
         ELSE
            dns(i) = dns_fmax * (omg(i)/2.5/omg_p)**(-5.0)
         ENDIF
      ENDDO
   
   END SUBROUTINE wspc_dns
  
   SUBROUTINE dspc_cos2(ddr, cos2)

      IMPLICIT NONE

      REAL(wp), DIMENSION(0:wdrn-1), INTENT(IN)  :: ddr
      REAL(wp), DIMENSION(0:wdrn-1), INTENT(OUT) :: cos2

      INTEGER(iwp)  :: i

      DO i = 0, wdrn-1
         cos2(i) = 1.0/pi * COS(ddr(i)/2.0)**2.0 
      ENDDO

   END SUBROUTINE dspc_cos2
  
END PROGRAM SCM
