
MODULE wave_para_mod

    USE basic_constants_and_equations_mod

    USE kinds

    USE cpulog,                                                                &
        ONLY:  cpu_log,                                                        &
               log_point,                                                      &
               log_point_s

    USE indices,                                                               &
        ONLY:  nxl, nxr, nys, nyn, nxlg, nxrg, nysg, nyng,                     &
               nzb, nzt, topo_flags

    USE arrays_3d,                                                             &
        ONLY:  zu, zw, ddzw, rho_air, drho_air, u, v, tend

    USE netcdf_data_input_mod,                                                 &
        ONLY:  check_existence,                                                &
               close_input_file,                                               &
               get_attribute,                                                  &
               get_dimension_length,                                           &
               get_variable,                                                   &
               input_pids_rghldyn,                                             &
               input_pids_wspcdyn,                                             &
               inquire_num_variables,                                          &
               inquire_variable_names,                                         &
               input_file_rghldyn,                                             &
               input_file_wspcdyn,                                             &
               num_var_pids,                                                   &
               open_read_file,                                                 &
               pids_id

    USE control_parameters,                                                    &
        ONLY:  wave_para,                                                      &
               coupling_char,                                                  &
               simulated_time,                                                 &
               end_time,                                                       &
               message_string,                                                 &
               spinup_time,                                                    &
               dt_3d,                                                          &
               time_since_reference_point,                                     &
               average_count_3d 

    USE surface_mod,                                                           &
        ONLY:  surf_def_h,                                                     &
               surf_type

    IMPLICIT NONE

    TYPE rghldyn_type

       CHARACTER(LEN=100), DIMENSION(:), ALLOCATABLE ::  var_names         !< list of variable in dynamic input file

       INTEGER(iwp) ::  nt                !< number of time levels in rghldyn input file
       INTEGER(iwp) ::  tind              !< time index for reference time in wave parameterization nesting
       INTEGER(iwp) ::  tind_p            !< time index for following time in wave parameterization nesting

       LOGICAL      ::  init = .FALSE.    !< flag indicating that wave parameterization nesting is already initialized

       REAL(wp), DIMENSION(:), ALLOCATABLE ::  time             !< time levels in rghldyn input file

       REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  z0

    END TYPE rghldyn_type

    TYPE wspcdyn_type

       CHARACTER(LEN=100), DIMENSION(:), ALLOCATABLE ::  var_names         !< list of variable in wspcdyn input file
       
       INTEGER(iwp) ::  nt                !< number of time levels in wspcdyn input file
       INTEGER(iwp) ::  tind              !< time index for reference time in wave parameterization nesting
       INTEGER(iwp) ::  tind_p            !< time index for following time in wave parameterization nesting

       LOGICAL      ::  init = .FALSE.    !< flag indicating that wave parameterization nesting is already initialized

       REAL(wp), DIMENSION(:), ALLOCATABLE ::  time             !< time levels in rghldyn input file

       REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  sw

    END TYPE wspcdyn_type

    INTEGER(iwp)        ::  wave_para_mode=0
    CHARACTER (LEN=20)  ::  wave_mode='irregular'
    CHARACTER (LEN=20)  ::  wave_spectrum='donelan-swell'

    CHARACTER (LEN=20)  ::  allo_indicator='no'

    INTEGER(iwp) ::  mfl_pr_count = 0                         !< counter for mflx profiles

    REAL(wp) :: ccf
    REAL(wp) ::  fac_dt                    !< interpolation factor

    REAL(wp) ::  alphacha
    REAL(wp) ::  dcc=1.4659_wp
    REAL(wp) ::  wa_d=2.0_wp
    REAL(wp) ::  swdr=0.0_wp

    REAL(wp) ::  donelan_wm10=10.0_wp

    REAL(wp) ::  wmflt0=-9999.0_wp         !< time start to exert wave-induced stress
    REAL(wp) ::  wmfldt=0.0_wp             !< relaxation time from 0% to 100% wave-induced stress

    INTEGER(iwp)  :: omgn=101
    REAL(wp)      :: omg_st=1.0e-2, omg_en=50.0
    INTEGER(iwp)  :: wdrn=25
    REAL(wp)      :: wdr_st=0.0, wdr_en=2.0*pi
    REAL(wp)      :: fetch=1.0e5

    INTEGER(iwp)  :: ind10d, ind10u

    INTEGER(iwp), PARAMETER :: dczitgn=101

    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  omg, mspc
    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  wdr, dspc
    REAL(wp), DIMENSION(:,:), ALLOCATABLE ::  wspc

    REAL(wp)                              ::  wn_d=0.0628_wp
    REAL(wp)                              ::  wa_s, wn_s, spv_s

    REAL(wp)                              ::  omg_c=1.0_wp

    REAL(wp)                              ::  mflx_ww
    REAL(wp)                              ::  mfly_ww
    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  mflx_sw
    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  mfly_sw
    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  z_itg
    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  mflx_itg
    REAL(wp), DIMENSION(:),   ALLOCATABLE ::  mfly_itg
    REAL(wp), DIMENSION(:,:), ALLOCATABLE ::  mflx_sw_av
    REAL(wp), DIMENSION(:,:), ALLOCATABLE ::  mfly_sw_av

    REAL(wp) :: cbeta=0.0_wp
    REAL(wp) :: betag=0.0_wp
    REAL(wp) :: betad=0.0_wp

    TYPE(rghldyn_type) ::  rghldyn
    TYPE(wspcdyn_type) ::  wspcdyn

    INTERFACE dc
       MODULE PROCEDURE dc
    END INTERFACE dc

    INTERFACE dcz
       MODULE PROCEDURE dcz
    END INTERFACE dcz

    INTERFACE geomspace
       MODULE PROCEDURE geomspace
    END INTERFACE geomspace

    INTERFACE wspc_para
       MODULE PROCEDURE wspc_para
    END INTERFACE wspc_para

    INTERFACE wave_para_check_data_output_pr
       MODULE PROCEDURE wave_para_check_data_output_pr
    END INTERFACE wave_para_check_data_output_pr

    INTERFACE wave_para_check_data_output
       MODULE PROCEDURE wave_para_check_data_output
    END INTERFACE wave_para_check_data_output

    INTERFACE wave_para_parin
       MODULE PROCEDURE wave_para_parin
    END INTERFACE wave_para_parin

    INTERFACE wave_para_init
       MODULE PROCEDURE wave_para_init
    END INTERFACE wave_para_init

    INTERFACE wave_para_actions
       MODULE PROCEDURE wave_para_actions
       MODULE PROCEDURE wave_para_actions_ij
    END INTERFACE wave_para_actions

    INTERFACE wave_para_statistics
       MODULE PROCEDURE wave_para_statistics
    END INTERFACE wave_para_statistics

    INTERFACE wave_para_data_output_2d
       MODULE PROCEDURE wave_para_data_output_2d
    END INTERFACE wave_para_data_output_2d

    INTERFACE wave_para_3d_data_averaging
       MODULE PROCEDURE wave_para_3d_data_averaging
    END INTERFACE wave_para_3d_data_averaging

    PUBLIC dc,                                                         &
           dcz,                                                        &
           geomspace,                                                  &
           wave_para_parin,                                            &
           wave_para_init,                                             &
           wave_para_actions,                                          &
           wave_para_check_data_output_pr,                             &
           wave_para_check_data_output,                                &
           wave_para_statistics,                                       &
           wave_para_data_output_2d,                                   &
           wave_para_3d_data_averaging,                                &
           wspc_para

 CONTAINS

 SUBROUTINE wave_para_parin

    CHARACTER (LEN=80) ::  line

    NAMELIST /wave_para_parameters/                                    &
                               wave_para_mode,                         &
                               wave_mode,                              &
                               wave_spectrum,                          &
                               wa_d,                                   &
                               wn_d,                                   &
                               swdr,                                   &
                               dcc,                                    &
                               betad,                                  &
                               wmflt0,                                 &
                               wmfldt,                                 &
                               donelan_wm10

!-- Try to find wave parameterization model package:
    REWIND ( 11 )
    line = ' '
    DO WHILE ( INDEX ( line, '&wave_para_parameters' ) == 0 )
       READ ( 11, '(A)', END = 12 )  line
    ENDDO
    BACKSPACE ( 11 )

!
!-- Read user-defined namelist:
    READ ( 11, wave_para_parameters, ERR = 10, END = 12 )
!
!-- Set flag that indicates that the wind-wave interaction model is switched on:    

    IF ( wave_para_mode == 0 ) THEN
       wave_para = .FALSE.
    ELSEIF ( wave_para_mode == 1 .OR. wave_para_mode == 2 ) THEN
       wave_para = .TRUE.
    ELSE
       WRITE(*,*) "wrong wave parameterization mode."
       STOP ! to do
    ENDIF

    GOTO 12

 10 BACKSPACE ( 11 )
    READ ( 11, '(A)' ) line
    CALL parin_fail_message( 'wave_para_parameters', line )

 12 CONTINUE

 END SUBROUTINE wave_para_parin 

 !--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Subroutine for checking data output of profiles for chemistry model
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE wave_para_check_data_output_pr( variable, var_count, unit, dopr_unit )

    USE profil_parameter,                                                                          &
        ONLY:  dopr_index

    USE statistics,                                                                                &
        ONLY:  hom, pr_palm, statistic_regions

    CHARACTER (LEN=*) ::  unit      !<
    CHARACTER (LEN=*) ::  variable  !<
    CHARACTER (LEN=*) ::  dopr_unit !< local value of dopr_unit

    INTEGER(iwp) ::  var_count      !<

    SELECT CASE ( TRIM( variable ) )

       CASE ( 'mflx_ww' )
           mfl_pr_count = mfl_pr_count + 1
           dopr_index(var_count) = pr_palm + mfl_pr_count
           dopr_unit = 'm2/s2'
           unit = dopr_unit
           hom(:,2,dopr_index(var_count),:) = SPREAD( zw, 2, statistic_regions+1 )

       CASE ( 'mfly_ww' )
           mfl_pr_count = mfl_pr_count + 1
           dopr_index(var_count) = pr_palm + mfl_pr_count
           dopr_unit = 'm2/s2'
           unit = dopr_unit
           hom(:,2,dopr_index(var_count),:) = SPREAD( zw, 2, statistic_regions+1 )

       CASE ( 'mflx_sw' )
           mfl_pr_count = mfl_pr_count + 1
           dopr_index(var_count) = pr_palm + mfl_pr_count
           dopr_unit = 'm2/s2'
           unit = dopr_unit
           hom(:,2,dopr_index(var_count),:) = SPREAD( zw, 2, statistic_regions+1 )

       CASE ( 'mfly_sw' )
           mfl_pr_count = mfl_pr_count + 1
           dopr_index(var_count) = pr_palm + mfl_pr_count
           dopr_unit = 'm2/s2'
           unit = dopr_unit
           hom(:,2,dopr_index(var_count),:) = SPREAD( zw, 2, statistic_regions+1 )

       CASE DEFAULT
          unit = 'illegal'

    END SELECT

 END SUBROUTINE wave_para_check_data_output_pr

 !--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Set the unit of user defined output quantities. For those variables not recognized by the user,
!> the parameter unit is set to "illegal", which tells the calling routine that the output variable
!> is not defined and leads to a program abort.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE wave_para_check_data_output( variable, unit )


    CHARACTER (LEN=*) ::  unit      !<
    CHARACTER (LEN=*) ::  variable  !<


    SELECT CASE ( TRIM( variable ) )

       ! BOC - Xu
       CASE ( 'mflx_sw*' )
          unit = 'm2/s2'

       CASE ( 'mfly_sw*' )
          unit = 'm2/s2'
       ! EOC - Xu

       CASE DEFAULT
          unit = 'illegal'

    END SELECT


 END SUBROUTINE wave_para_check_data_output


 !-------------------------------------------------------------------------------!
!> Description:
!> Calculation of horizontally averaged profiles for mflx.
!-------------------------------------------------------------------------------!
 SUBROUTINE wave_para_statistics( mode, sr, tn )

    USE control_parameters,                                                                        &
        ONLY:  max_pr_user

    USE statistics,                                                                                &
        ONLY:  pr_palm, rmask, sums_l

    CHARACTER(LEN=*) ::  mode  !<

    INTEGER(iwp) ::  i   !<
    INTEGER(iwp) ::  j   !<
    INTEGER(iwp) ::  k   !<
    INTEGER(iwp) ::  ii  !<
    INTEGER(iwp) ::  sr  !<
    INTEGER(iwp) ::  tn  !<

    IF ( mode == 'profiles' )  THEN

       !$OMP DO
       DO  i = nxl, nxr
          DO  j = nys, nyn
             DO  k = nzb+1, nzt
                sums_l(k,pr_palm+3,tn) = sums_l(k,pr_palm+3,tn) +                               &
                                         mflx_sw(k) *                                           &
                                         rmask(j,i,sr)  * MERGE( 1.0_wp, 0.0_wp,                &
                                         BTEST( topo_flags(k,j,i), 0 ) )

                sums_l(k,pr_palm+4,tn) = sums_l(k,pr_palm+4,tn) +                               &
                                         mfly_sw(k) *                                           &
                                         rmask(j,i,sr)  * MERGE( 1.0_wp, 0.0_wp,                &
                                         BTEST( topo_flags(k,j,i), 0 ) )
             ENDDO
             ! Index may be wrong if other submodules are used in parallel???
             sums_l(nzb,pr_palm+1,tn) = sums_l(nzb,pr_palm+1,tn)                                &
                                                  + mflx_ww      * rmask(j,i,sr)
             sums_l(nzb,pr_palm+2,tn) = sums_l(nzb,pr_palm+2,tn)                                &
                                                  + mfly_ww      * rmask(j,i,sr)
             sums_l(nzb,pr_palm+3,tn) = sums_l(nzb,pr_palm+3,tn)                                &
                                                  + mflx_sw(nzb) * rmask(j,i,sr)
             sums_l(nzb,pr_palm+4,tn) = sums_l(nzb,pr_palm+4,tn)                                &
                                                  + mfly_sw(nzb) * rmask(j,i,sr)
          ENDDO
       ENDDO

    ELSEIF ( mode == 'time_series' )  THEN
!
!--    TODO

    ENDIF

 END SUBROUTINE wave_para_statistics   


 SUBROUTINE wave_para_3d_data_averaging( mode, variable )

    CHARACTER(LEN=*) ::  mode      !<
    CHARACTER(LEN=*) ::  variable  !<

    INTEGER(iwp) ::  i  !<
    INTEGER(iwp) ::  j  !<
    INTEGER(iwp) ::  k  !<

    IF ( mode == 'allocate' )  THEN

       SELECT CASE ( TRIM( variable ) )

          CASE ( 'mflx_sw*' )
              IF ( .NOT. ALLOCATED( mflx_sw_av ) )  THEN
                 ALLOCATE( mflx_sw_av(nysg:nyng,nxlg:nxrg) )
              ENDIF
              mflx_sw_av = 0.0_wp

          CASE ( 'mfly_sw*' )
              IF ( .NOT. ALLOCATED( mfly_sw_av ) )  THEN
                 ALLOCATE( mfly_sw_av(nysg:nyng,nxlg:nxrg) )
              ENDIF
              mfly_sw_av = 0.0_wp

          CASE DEFAULT
             CONTINUE

       END SELECT

    ELSEIF ( mode == 'sum' )  THEN

       SELECT CASE ( TRIM( variable ) )

          CASE ( 'mflx_sw*' )
             IF ( ALLOCATED( mflx_sw_av ) )  THEN
                DO  i = nxl, nxr
                   DO  j = nys, nyn
                      mflx_sw_av(j,i) = mflx_sw_av(j,i) + mflx_sw(nzb)
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'mfly_sw*' )
             IF ( ALLOCATED( mfly_sw_av ) )  THEN
                DO  i = nxl, nxr
                   DO  j = nys, nyn
                      mfly_sw_av(j,i) = mfly_sw_av(j,i) + mfly_sw(nzb)
                   ENDDO
                ENDDO
             ENDIF

          CASE DEFAULT
             CONTINUE

       END SELECT

    ELSEIF ( mode == 'average' )  THEN

       SELECT CASE ( TRIM( variable ) )

          CASE ( 'mflx_sw*' )
             IF ( ALLOCATED( mflx_sw_av ) )  THEN
                DO  i = nxl, nxr
                   DO  j = nys, nyn
                      mflx_sw_av(j,i) = mflx_sw_av(j,i) / REAL( average_count_3d, KIND=wp )
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'mfly_sw*' )
             IF ( ALLOCATED( mfly_sw_av ) )  THEN
                DO  i = nxl, nxr
                   DO  j = nys, nyn
                      mfly_sw_av(j,i) = mfly_sw_av(j,i) / REAL( average_count_3d, KIND=wp )
                   ENDDO
                ENDDO
             ENDIF

       END SELECT

    ENDIF

 END SUBROUTINE wave_para_3d_data_averaging



 SUBROUTINE wave_para_data_output_2d( av, variable, found, grid, local_pf, two_d, nzb_do, nzt_do )

    IMPLICIT NONE

    CHARACTER(LEN=*) ::  grid      !<
    CHARACTER(LEN=*) ::  variable  !<

    INTEGER(iwp) ::  av      !< flag to control data output of instantaneous or time-averaged data
    INTEGER(iwp) ::  i       !< grid index along x-direction
    INTEGER(iwp) ::  j       !< grid index along y-direction
    INTEGER(iwp) ::  k       !< grid index along z-direction
    INTEGER(iwp) ::  m       !< running index surface elements
    INTEGER(iwp) ::  nzb_do  !< lower limit of the domain (usually nzb)
    INTEGER(iwp) ::  nzt_do  !< upper limit of the domain (usually nzt+1)

    LOGICAL ::  resorted  !< flag if output is already resorted

    LOGICAL      ::  found  !<
    LOGICAL      ::  two_d  !< flag parameter that indicates 2D variables (horizontal cross sections)

    REAL(wp) ::  fill_value = -999.0_wp    !< value for the _FillValue attribute

    REAL(wp), DIMENSION(nxl:nxr,nys:nyn,nzb_do:nzt_do) ::  local_pf  !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
    IF ( av == 0  .OR.  local_pf(nxl,nys,nzb_do) == 0.0_wp  .OR.  two_d )  CONTINUE

    found = .TRUE.

    SELECT CASE ( TRIM( variable ) )

       CASE ( 'mflx_sw*_xy' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   local_pf(i,j,nzb+1) = mflx_sw(nzb)
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( mflx_sw_av ) )  THEN
                ALLOCATE( mflx_sw_av(nysg:nyng,nxlg:nxrg) )
                mflx_sw_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   local_pf(i,j,nzb+1) = mflx_sw_av(j,i)
                ENDDO
             ENDDO
          ENDIF
          two_d = .TRUE.
          grid  = 'zu1'

       CASE ( 'mfly_sw*_xy' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   local_pf(i,j,nzb+1) = mfly_sw(nzb)
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( mfly_sw_av ) )  THEN
                ALLOCATE( mfly_sw_av(nysg:nyng,nxlg:nxrg) )
                mfly_sw_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   local_pf(i,j,nzb+1) = mfly_sw_av(j,i)
                ENDDO
             ENDDO
          ENDIF
          two_d = .TRUE.
          grid  = 'zu1'

       CASE DEFAULT
          found = .FALSE.
          grid  = 'none'

    END SELECT

 END SUBROUTINE wave_para_data_output_2d



 SUBROUTINE wave_para_init

    INTEGER(iwp) ::  i, j, k
    REAL(wp)     ::  diff, diff_min

    IF ( wave_para_mode == 0 ) THEN

    ELSEIF ( wave_para_mode == 1 ) THEN

       ALLOCATE( rghldyn%z0(0:1,nys:nyn,nxl:nxr) )

       CALL rghldyn_input

       !-- Check if sufficient time steps are provided to cover the entire 
       !-- simulation. Note, dynamic input is only required for the 3D simulation,
       !-- not for the soil/wall spinup. However, as the spinup time is added
       !-- to the end_time, this must be considered here.

       IF ( end_time - spinup_time > rghldyn%time(rghldyn%nt-1) )  THEN
          message_string = 'end_time of the simulation exceeds the ' //        &
                           'time dimension in the rghldyn input file.'
          CALL message( 'rghldyn_init', 'PA0183', 1, 2, 0, 6, 0 )
       ENDIF

    ELSEIF ( wave_para_mode == 2 ) THEN

       ! Find the index of the two height levels cloest to 10m
       ind10d = 0
       diff_min = ABS(zu(0) - 10.0_wp)
       DO k = 1, nzt+1
          IF ( zu(k) <= 10.0_wp ) THEN
             diff = ABS(zu(k) - 10.0_wp)
             IF ( diff < diff_min ) THEN
                diff_min = diff
                ind10d = k
             ENDIF
          ENDIF
       ENDDO
       ind10u = ind10d + 1

       alphacha = 0.012_wp

       swdr = ( 270.0_wp - swdr ) * pi / 180.0_wp

       IF ( wave_mode == 'dynamic' ) THEN

          CALL wspcdyn_input

          !-- Check if sufficient time steps are provided to cover the entire
          !-- simulation. Note, dynamic input is only required for the 3D simulation,
          !-- not for the soil/wall spinup. However, as the spinup time is added
          !-- to the end_time, this must be considered here.

          !IF ( end_time - spinup_time > wspcdyn%time(wspcdyn%nt-1) )  THEN
          !   message_string = 'end_time of the simulation exceeds the ' //        &
          !                    'time dimension in the wspcdyn input file.'
          !   CALL message( 'wspcdyn_init', 'PA0183', 1, 2, 0, 6, 0 )
          !ENDIF

          IF (ALLOCATED(wspc))   DEALLOCATE(wspc);  ALLOCATE( wspc(0:omgn-1,0:wdrn-1) )

       ELSEIF ( wave_mode == 'irregular' ) THEN

          IF (ALLOCATED(omg))    DEALLOCATE(omg);   ALLOCATE( omg(0:omgn-1) ) 
          IF (ALLOCATED(mspc))   DEALLOCATE(mspc);  ALLOCATE( mspc(0:omgn-1) )

          IF (ALLOCATED(wdr))    DEALLOCATE(wdr);   ALLOCATE( wdr(0:wdrn-1) )
          IF (ALLOCATED(dspc))   DEALLOCATE(dspc);  ALLOCATE( dspc(0:wdrn-1) )

          IF (ALLOCATED(wspc))   DEALLOCATE(wspc);  ALLOCATE( wspc(0:omgn-1,0:wdrn-1) )
           
          CALL geomspace(omg_st, omg_en, omgn, omg)
          CALL linspace(wdr_st, wdr_en, wdrn, wdr)

          SELECT CASE ( wave_spectrum )

             CASE ( 'donelan-local' )

             CASE ( 'donelan-swell' )
                CALL wspc_dns(omg, mspc, donelan_wm10)

          END SELECT

          CALL dspc_cos2(wdr-swdr, dspc, .TRUE.)

          DO j = 0, omgn-1
             DO i = 0, wdrn-1
                wspc(j,i) = mspc(j) * dspc(i)
             ENDDO
          ENDDO

          CALL wspc_para

       ENDIF

       IF (ALLOCATED(mflx_sw)) DEALLOCATE(mflx_sw); ALLOCATE( mflx_sw(nzb:nzt+1) )
       IF (ALLOCATED(mfly_sw)) DEALLOCATE(mfly_sw); ALLOCATE( mfly_sw(nzb:nzt+1) )

       IF (ALLOCATED(z_itg))   DEALLOCATE(z_itg);   ALLOCATE( z_itg(0:dczitgn-1) )
       IF (ALLOCATED(mflx_itg)) DEALLOCATE(mflx_itg); ALLOCATE( mflx_itg(0:dczitgn-1) )
       IF (ALLOCATED(mfly_itg)) DEALLOCATE(mfly_itg); ALLOCATE( mfly_itg(0:dczitgn-1) )
       IF (ALLOCATED(mflx_sw_av)) DEALLOCATE(mflx_sw_av); ALLOCATE( mflx_sw_av(nysg:nyng,nxlg:nxrg) )
       IF (ALLOCATED(mfly_sw_av)) DEALLOCATE(mfly_sw_av); ALLOCATE( mfly_sw_av(nysg:nyng,nxlg:nxrg) )

       mflx_ww  = 0.0_wp
       mfly_ww  = 0.0_wp
       mflx_sw  = 0.0_wp
       mfly_sw  = 0.0_wp
       
       !CALL geomspace(2.0e-4_wp, 10.0_wp, dczitgn, z_itg)
       mflx_itg = 0.0_wp
       mfly_itg = 0.0_wp
    ENDIF

 END SUBROUTINE wave_para_init


 SUBROUTINE rghldyn_input

!-- Initialize wave dynamic in first call.
    IF ( .NOT. rghldyn%init )  THEN
#if defined ( __netcdf )
!--    Open file in read-only mode
       CALL open_read_file( TRIM( input_file_rghldyn ) //                         &
                            TRIM( coupling_char ), pids_id )

!--    At first, inquire number of variables.
       CALL inquire_num_variables( pids_id, num_var_pids )

!--    Allocate memory to store variable names.
       ALLOCATE( rghldyn%var_names(1:num_var_pids) )
       CALL inquire_variable_names( pids_id, rghldyn%var_names )

!--    Read time dimension, allocate memory and finally read time array
       CALL get_dimension_length( pids_id, rghldyn%nt, 'time' )
       IF ( check_existence( rghldyn%var_names, 'time' ) )  THEN
          ALLOCATE( rghldyn%time(0:rghldyn%nt-1) )
          CALL get_variable( pids_id, 'time', rghldyn%time )
       ENDIF

!--    Close input file
       CALL close_input_file( pids_id )
#endif
    ENDIF

!-- Check if wave dynamic data input is required.
    IF ( rghldyn%time(rghldyn%tind_p) <=                                        &
         MAX( time_since_reference_point, 0.0_wp)  .OR.                         &
         .NOT.  rghldyn%init )  THEN
       CONTINUE

!-- Return otherwise
    ELSE
       RETURN
    ENDIF      

!-- CPU measurement
    CALL cpu_log( log_point_s(86), 'NetCDF input forcing', 'start' )

!-- Obtain time index for current point in time. Note, the time coordinate
!-- in the input file is always relative to the initial time in UTC, i.e.
!-- the time coordinate always starts at 0.0 even if the initial UTC is e.g.
!-- 7200.0. Further, since time_since_reference_point is negative here when 
!-- spinup is applied, use MAX function to obtain correct time index. 
    rghldyn%tind = MINLOC( ABS( rghldyn%time -                                 &
                                MAX( time_since_reference_point, 0.0_wp)       &
                              ), DIM = 1 ) - 1
    rghldyn%tind_p = rghldyn%tind + 1
    ! time_since_reference_point: simulation time - coupling start time

#if defined ( __netcdf )
!-- Open file in read-only mode
    CALL open_read_file( TRIM( input_file_rghldyn ) //                         &
                         TRIM( coupling_char ), pids_id )

    IF ( check_existence( rghldyn%var_names, 'z0' ) )  THEN
       CALL get_variable( pids_id, 'z0',                                       &
                          rghldyn%z0(0:1,nys:nyn,nxl:nxr),                     &
                          nxl+1, nys+1, rghldyn%tind+1,                        &
                          nxr-nxl+1, nyn-nys+1, 2, .TRUE. )
    ENDIF

!-- Close input file
    CALL close_input_file( pids_id )
#endif

!-- Set control flag to indicate that boundary data has been initially
!-- input.
    rghldyn%init = .TRUE.

!-- End of CPU measurement
    CALL cpu_log( log_point_s(86), 'NetCDF input forcing', 'stop' )

 END SUBROUTINE rghldyn_input


 SUBROUTINE wspcdyn_input

!-- Initialize wave dynamic in first call.
    IF ( .NOT. wspcdyn%init )  THEN
#if defined ( __netcdf )
!--    Open file in read-only mode
       CALL open_read_file( TRIM( input_file_wspcdyn ) //                         &
                            TRIM( coupling_char ), pids_id )

!--    At first, inquire number of variables.
       CALL inquire_num_variables( pids_id, num_var_pids )

!--    Allocate memory to store variable names.
       ALLOCATE( wspcdyn%var_names(1:num_var_pids) )
       CALL inquire_variable_names( pids_id, wspcdyn%var_names )

!--    Read time dimension, allocate memory and finally read time array
       CALL get_dimension_length( pids_id, wspcdyn%nt, 'time' )
       IF ( check_existence( wspcdyn%var_names, 'time' ) )  THEN
          ALLOCATE( wspcdyn%time(0:wspcdyn%nt-1) )
          CALL get_variable( pids_id, 'time', wspcdyn%time )
       ENDIF

!--    Read time dimension, allocate memory and finally read time array
       CALL get_dimension_length( pids_id, omgn, 'frequency' )
       IF ( check_existence( wspcdyn%var_names, 'frequency' ) )  THEN
          IF (ALLOCATED(omg)) DEALLOCATE(omg); ALLOCATE( omg(0:omgn-1) )
          CALL get_variable( pids_id, 'frequency', omg )
       ENDIF

!--    Read time dimension, allocate memory and finally read time array
       CALL get_dimension_length( pids_id, wdrn, 'direction' )
       IF ( check_existence( wspcdyn%var_names, 'direction' ) )  THEN
          IF (ALLOCATED(wdr)) DEALLOCATE(wdr); ALLOCATE( wdr(0:wdrn-1) )
          CALL get_variable( pids_id, 'direction', wdr )
       ENDIF

!--    Close input file
       CALL close_input_file( pids_id )
#endif
    ENDIF

!-- Check if wave dynamic data input is required.
    IF ( wspcdyn%time(wspcdyn%tind_p) <=                                        &
         MAX( time_since_reference_point, 0.0_wp)  .OR.                         &
         .NOT.  wspcdyn%init )  THEN
       CONTINUE

!-- Return otherwise
    ELSE
       RETURN
    ENDIF      

!-- CPU measurement
    CALL cpu_log( log_point_s(86), 'NetCDF input forcing', 'start' )

!-- Obtain time index for current point in time. Note, the time coordinate
!-- in the input file is always relative to the initial time in UTC, i.e.
!-- the time coordinate always starts at 0.0 even if the initial UTC is e.g.
!-- 7200.0. Further, since time_since_reference_point is negative here when 
!-- spinup is applied, use MAX function to obtain correct time index. 
    wspcdyn%tind = MINLOC( ABS( wspcdyn%time -                                 &
                                MAX( time_since_reference_point, 0.0_wp)       &
                              ), DIM = 1 ) - 1
    wspcdyn%tind_p = wspcdyn%tind + 1
    ! time_since_reference_point: simulation time - coupling start time

#if defined ( __netcdf )
!-- Open file in read-only mode
    CALL open_read_file( TRIM( input_file_wspcdyn ) //                         &
                         TRIM( coupling_char ), pids_id )

    IF ( check_existence( wspcdyn%var_names, 'sw' ) )  THEN
       IF ( ALLOCATED(wspcdyn%sw) ) DEALLOCATE(wspcdyn%sw)
       ALLOCATE( wspcdyn%sw(0:1,0:omgn-1,0:wdrn-1) )
       CALL get_variable( pids_id, 'sw',                                       &
                          wspcdyn%sw(0:1,0:omgn-1,0:wdrn-1),                   &
                          1, 1, wspcdyn%tind+1,                                &
                          wdrn, omgn, 2, .TRUE. )
    ENDIF

!-- Close input file
    CALL close_input_file( pids_id )
#endif

!-- Set control flag to indicate that boundary data has been initially
!-- input.
    wspcdyn%init = .TRUE.

!-- End of CPU measurement
    CALL cpu_log( log_point_s(86), 'NetCDF input forcing', 'stop' )

 END SUBROUTINE wspcdyn_input


 SUBROUTINE rghldyn_itp

    TYPE(surf_type), POINTER     ::  surf

    REAL(wp) ::  z0

    INTEGER(iwp) :: m, i, j, k

    surf    => surf_def_h(0)

    DO m = 1, surf%ns
       i   = surf%i(m)
       j   = surf%j(m)
       k   = surf%k(m)

       surf%z0(m) = interpolate_in_time( rghldyn%z0(0,j,i), rghldyn%z0(1,j,i), fac_dt )
    ENDDO

 END SUBROUTINE rghldyn_itp


 SUBROUTINE wspcdyn_itp

    INTEGER(iwp) :: i, j


    !IF (ALLOCATED(wspc))   DEALLOCATE(wspc);  ALLOCATE( wspc(0:omgn-1,0:wdrn-1) )

    DO j = 0, omgn-1
       DO i = 0, wdrn-1
          wspc(j,i) = interpolate_in_time( wspcdyn%sw(0,j,i), wspcdyn%sw(1,j,i), fac_dt )
       ENDDO
    ENDDO

    CALL wspc_para

 END SUBROUTINE wspcdyn_itp


 SUBROUTINE calc_mfl_sw( location )

    CHARACTER(LEN=*) ::  location

    REAL(wp)     ::  flag           !< flag to mask topography
    REAL(wp)     ::  mask_bottom

    INTEGER(iwp) :: i, j, k

    SELECT CASE ( location )

       CASE ( 'u-tendency' )

          DO  i = nxlg, nxrg
             DO  j = nysg, nyng
                DO  k = nzb+1, nzt
                   flag = MERGE( 1.0_wp, 0.0_wp, BTEST( topo_flags(k,j,i), 1 ) )
                   tend(k,j,i) = tend(k,j,i) - flag *                                            &
                                     ( mflx_sw(k) - mflx_sw(k-1) ) * ddzw(k)
                ENDDO
             ENDDO
          ENDDO

       CASE ( 'v-tendency' )

          DO  i = nxlg, nxrg
             DO  j = nysg, nyng
                DO  k = nzb+1, nzt
                   flag = MERGE( 1.0_wp, 0.0_wp, BTEST( topo_flags(k,j,i), 2 ) )
                   tend(k,j,i) = tend(k,j,i) - flag *                                            &
                                     ( mfly_sw(k) - mfly_sw(k-1) ) * ddzw(k)
                ENDDO
             ENDDO
          ENDDO

       CASE DEFAULT
          CONTINUE
 
    END SELECT

 END SUBROUTINE calc_mfl_sw


 SUBROUTINE calc_mfl_sw_ij( i, j, component )

    IMPLICIT NONE

    INTEGER(iwp) ::  component  !< component of momentum equation
    INTEGER(iwp) ::  i          !< running index x direction
    INTEGER(iwp) ::  j          !< running index y direction
    INTEGER(iwp) ::  k          !< running index z direction

    REAL(wp)     ::  flag           !< flag to mask topography
    REAL(wp)     ::  mask_bottom

!
!-- Compute Coriolis terms for the three velocity components
    SELECT CASE ( component )

!
!--    u-component
       CASE ( 1 )
          DO  k = nzb+1, nzt
!
!--          Predetermine flag to mask topography
             flag        = MERGE( 1.0_wp, 0.0_wp, BTEST( topo_flags(k,j,i), 1 ) )
             !mask_bottom = MERGE( 1.0_wp, 0.0_wp, BTEST( topo_flags(k-1,j,i), 8 ) )

             tend(k,j,i) = tend(k,j,i) - flag *                                                 &
                         ( mflx_sw(k) - mflx_sw(k-1) ) * ddzw(k)
          ENDDO
!
!--    v-component
       CASE ( 2 )
          DO  k = nzb+1, nzt
!
!--          Predetermine flag to mask topography
             flag        = MERGE( 1.0_wp, 0.0_wp, BTEST( topo_flags(k,j,i), 2 ) )
             !mask_bottom = MERGE( 1.0_wp, 0.0_wp, BTEST( topo_flags(k-1,j,i), 8 ) )

             tend(k,j,i) = tend(k,j,i) - flag *                                                 &
                         ( mfly_sw(k) - mfly_sw(k-1) ) * ddzw(k)
          ENDDO

       CASE DEFAULT
          CONTINUE

    END SELECT

 END SUBROUTINE calc_mfl_sw_ij


 SUBROUTINE wave_para_actions( location )

    CHARACTER(LEN=*) ::  location

    SELECT CASE ( location )

       CASE ( 'before_timestep' )

          IF ( wave_para_mode == 1 )  CALL rghldyn_input

          IF ( wave_para_mode == 2 .AND. wave_mode == 'dynamic' ) CALL wspcdyn_input

       CASE ( 'u-tendency' )

          IF ( wave_para_mode == 2 )  CALL calc_mfl_sw( location )

       CASE ( 'v-tendency' )

          IF ( wave_para_mode == 2 )  CALL calc_mfl_sw( location )

       CASE ( 'after_pressure_solver' )
          
          IF ( wave_para_mode == 1 )  THEN
             CALL rghldyn_itp_fac
             CALL rghldyn_itp

          ELSEIF ( wave_para_mode == 2 .AND. wave_mode == 'dynamic' ) THEN

             CALL wspcdyn_itp_fac
             CALL wspcdyn_itp

             CALL wspc_para

          ENDIF

       CASE ( 'after_timestep' ) 

          IF ( simulated_time < wmflt0 ) THEN
             ccf = 0.0_wp
          ELSEIF ( simulated_time >= wmflt0 ) THEN
             ccf = MIN( (simulated_time - wmflt0) / (wmfldt+1.0E-6_wp), 1.0_wp)
          ENDIF

       CASE DEFAULT

          CONTINUE

    END SELECT

 END SUBROUTINE wave_para_actions


 SUBROUTINE wave_para_actions_ij( i, j, location )

    CHARACTER(LEN=*) ::  location

    INTEGER(iwp) ::  i
    INTEGER(iwp) ::  j

    SELECT CASE ( location )

       CASE ( 'u-tendency' )

          IF ( wave_para_mode == 2 )  CALL calc_mfl_sw_ij( i, j, 1 )

       CASE ( 'v-tendency' )

          IF ( wave_para_mode == 2 )  CALL calc_mfl_sw_ij( i, j, 2 )

       CASE DEFAULT
          CONTINUE

    END SELECT

 END SUBROUTINE wave_para_actions_ij



 SUBROUTINE rghldyn_itp_fac

!-- Determine interpolation factor and limit it to 1. This is because
!-- t+dt can slightly exceed time(tind_p) before boundary data is updated 
!-- again.
    fac_dt = ( time_since_reference_point                                   &
             - rghldyn%time(rghldyn%tind) + dt_3d ) /                       &
        ( rghldyn%time(rghldyn%tind_p) - rghldyn%time(rghldyn%tind) )

    fac_dt = MIN( 1.0_wp, fac_dt )

 END SUBROUTINE rghldyn_itp_fac


 SUBROUTINE wspcdyn_itp_fac

!-- Determine interpolation factor and limit it to 1. This is because
!-- t+dt can slightly exceed time(tind_p) before boundary data is updated
!-- again.
    fac_dt = ( time_since_reference_point                                   &
             - wspcdyn%time(wspcdyn%tind) + dt_3d ) /                       &
        ( wspcdyn%time(wspcdyn%tind_p) - wspcdyn%time(wspcdyn%tind) )

    fac_dt = MIN( 1.0_wp, fac_dt )

 END SUBROUTINE wspcdyn_itp_fac



 FUNCTION interpolate_in_time( var_t1, var_t2, fac  )

    REAL(wp)            :: interpolate_in_time !< time-interpolated boundary value
    REAL(wp)            :: var_t1              !< boundary value at t1
    REAL(wp)            :: var_t2              !< boundary value at t2
    REAL(wp)            :: fac                 !< interpolation factor

    interpolate_in_time = ( 1.0_wp - fac ) * var_t1 + fac * var_t2

 END FUNCTION interpolate_in_time


 ! Decay function for wave-induced stress
 FUNCTION dc(z, k)

    IMPLICIT NONE

    REAL(wp) :: dc
    REAL(wp) :: z, k

    dc = EXP(-dcc*k*z)

 END FUNCTION dc

 ! Decay function for wave-induced stress over z
 FUNCTION dcz(z, k)

    IMPLICIT NONE

    REAL(wp) :: dcz
    REAL(wp) :: z, k

    dcz = EXP(-dcc*k*z) / z

 END FUNCTION dcz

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
    step   = (log_v1 - log_v0) / (n - 1)

    DO i = 0, n-1
       varr(i) = 10**(log_v0 + i * step)
    ENDDO

 END SUBROUTINE geomspace

 
 SUBROUTINE wspc_jw(omg, sjw, uv10)

    IMPLICIT NONE

    REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
    REAL(wp), DIMENSION(0:omgn-1), INTENT(OUT) :: sjw
    REAL(wp), INTENT(IN)                       :: uv10

    REAL(wp)      :: alp
    REAL(wp)      :: omg_p
    REAL(wp)      :: r
    REAL(wp)      :: sjw_fmax

    INTEGER(iwp)  :: i

    alp   = 0.076*(ABS(uv10)**2.0/fetch/g)**0.22
    omg_p = 22.0*(g**2.0/ABS(uv10)/fetch)**0.333333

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


 SUBROUTINE wspc_dnl(omg, dnl, uv10)

    IMPLICIT NONE

    REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
    REAL(wp), DIMENSION(0:omgn-1), INTENT(OUT) :: dnl
    REAL(wp), INTENT(IN)                       :: uv10

    INTEGER(iwp)  :: i

    REAL(wp)      :: alp
    REAL(wp)      :: sgm
    REAL(wp)      :: gma
    REAL(wp)      :: dage=1.0/1.2
    REAL(wp)      :: omg_p
    REAL(wp)      :: r
    REAL(wp)      :: dnl_fmax

    alp   = 0.006*dage**0.55
    gma   = 1.7 + 6.0*LOG(dage)
    sgm   = 0.08*(1.0 + 4.0/dage**3.0)
    omg_p = 9.81/ABS(uv10)*dage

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


 SUBROUTINE wspc_dns(omg, dns, uv10)

    IMPLICIT NONE

    REAL(wp), DIMENSION(0:omgn-1), INTENT(IN)  :: omg
    REAL(wp), DIMENSION(0:omgn-1), INTENT(OUT) :: dns
    REAL(wp), INTENT(IN)                       :: uv10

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
    sgm   = 0.08*(1.0 + 4.0/dage**3.0)
    omg_p = 9.81/uv10*dage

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

 SUBROUTINE dspc_cos2(ddr, cos2, obs)

    !ddr : 1d array, direction sequence
    !obs : bool
    !    if true, dspc_cos2 = 1, but integration over (0,2pi) is not 1.
    !    This way makes sure that the wave spectrum at ddr=0 direction matchs exactly
    !    the measured wave spectrum at a certain direction;
    !    if false, it becomes a normal directional spectrum with integration over (0,2pi) is 1.

    IMPLICIT NONE

    REAL(wp), DIMENSION(0:wdrn-1), INTENT(IN)  :: ddr
    REAL(wp), DIMENSION(0:wdrn-1), INTENT(OUT) :: cos2
    LOGICAL, INTENT(IN)                        :: obs

    INTEGER(iwp)  :: i

    IF ( obs ) THEN
       DO i = 0, wdrn-1
          cos2(i) = COS(ddr(i)/2.0)**2.0
       ENDDO
    ELSE
       DO i = 0, wdrn-1
          cos2(i) = 1.0/pi * COS(ddr(i)/2.0)**2.0
       ENDDO
    ENDIF

 END SUBROUTINE dspc_cos2

 SUBROUTINE wspc_para

    IMPLICIT NONE

    INTEGER(iwp) :: j, i

    REAL(wp) :: y1, y2
    REAL(wp) :: m0, m1, m2

    m0 = 0.0; m1 = 0.0; m2 = 0.0
    DO j = 0, omgn-2
       DO i = 0, wdrn-2
          y1 = wspc(j,i)
          y2 = wspc(j+1,i+1)
          m0 = m0 + 0.5 * (y1+y2) * (omg(j+1)-omg(j)) * (wdr(i+1)-wdr(i))
          y1 = wspc(j,i)     * omg(j)
          y2 = wspc(j+1,i+1) * omg(j+1)
          m1 = m1 + 0.5 * (y1+y2) * (omg(j+1)-omg(j)) * (wdr(i+1)-wdr(i))
          y1 = wspc(j,i)     * omg(j)**2.0
          y2 = wspc(j+1,i+1) * omg(j+1)**2.0
          m2 = m2 + 0.5 * (y1+y2) * (omg(j+1)-omg(j)) * (wdr(i+1)-wdr(i))
       ENDDO
    ENDDO
    wa_s  = 2.0*SQRT(m0)
    wn_s  = (m1/m0)**2.0/g
    spv_s = SQRT(2.0*m2/m0)*wa_s

 END SUBROUTINE wspc_para

END MODULE wave_para_mod

