!> @file user_module.f90
!--------------------------------------------------------------------------------------------------!
! This file is part of the PALM model system.
!
! PALM is free software: you can redistribute it and/or modify it under the terms of the GNU General
! Public License as published by the Free Software Foundation, either version 3 of the License, or
! (at your option) any later version.
!
! PALM is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the
! implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
! Public License for more details.
!
! You should have received a copy of the GNU General Public License along with PALM. If not, see
! <http://www.gnu.org/licenses/>.
!
! Copyright 1997-2021 Leibniz Universitaet Hannover
!--------------------------------------------------------------------------------------------------!
!
!
! Description:
! ------------
!> Declaration of user-defined variables. This module may only be used in the user-defined routines
!> (contained in user_interface.f90).
!--------------------------------------------------------------------------------------------------!
 MODULE user

    USE arrays_3d

    ! BOC - Xu
    USE basic_constants_and_equations_mod
    ! EOC - Xu

    USE control_parameters

    USE cpulog

    ! BOC - maas
    USE grid_variables
    ! EOC - maas

    USE indices

    USE kinds

    USE pegrid

    USE statistics

    USE surface_mod

    ! BOC - Xu
    USE wave_para_mod,                                                                             &
        ONLY:  mflx_sw, mfly_sw
    ! EOC - Xu

    ! BOC - maas
    USE wind_turbine_model_mod,                                                                    &
        ONLY: tend_wtm_x, tend_wtm_y, tend_wtm_z
    ! EOC - maas

    IMPLICIT NONE

    INTEGER(iwp) ::  dots_num_palm      !<
    INTEGER(iwp) ::  dots_num_user = 0  !<
    INTEGER(iwp) ::  user_idummy        !<

    LOGICAL ::  user_module_enabled = .FALSE.  !<

    REAL(wp) ::  user_rdummy  !<

!
!-- Sample for user-defined output
!    REAL(wp) :: global_parameter  !< user defined global parameter

    ! BOC - maas
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  u_c       !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  u_c_av    !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  v_c       !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  v_c_av    !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  w_c       !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  w_c_av    !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uu_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uu_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uv_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uv_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uw_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uw_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vv_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vv_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vw_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vw_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  ww_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  ww_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uuu_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uuu_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uuv_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uuv_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uuw_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uuw_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uvv_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uvv_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uww_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  uww_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vvv_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vvv_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vvw_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vvw_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vww_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vww_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  www_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  www_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  utau11      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  utau11_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  utau12      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  utau12_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  utau13      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  utau13_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vtau12      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vtau12_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vtau22      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vtau22_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vtau23      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  vtau23_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  wtau13      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  wtau13_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  wtau23      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  wtau23_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  wtau33      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  wtau33_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  pu_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  pu_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  pv_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  pv_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  pw_c      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  pw_c_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  buo      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  buo_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  tauijSij      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  tauijSij_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  Ptw      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  Ptw_av   !< user defined array

    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  Pwtm      !< user defined array
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  Pwtm_av   !< user defined array
    ! EOC - maas

!    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  u2      !< user defined array
!    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  u2_av   !< user defined array
!    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE ::  ustvst  !< user defined array

    ! BOC - Xu
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE, PUBLIC ::  wu_sgs       !< SGS-scale momentum flux w"u"
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE, PUBLIC ::  wu_sgs_av    !< time-averaged SGS-scale momentum flux w"u"
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE, PUBLIC ::  wv_sgs       !< SGS-scale momentum flux w"v"
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE, PUBLIC ::  wv_sgs_av    !< time-averaged SGS-scale momentum flux w"v"
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE, PUBLIC ::  wpt_sgs     !< SGS-scale heat flux w"theta"
    REAL(wp), DIMENSION(:,:,:), ALLOCATABLE, PUBLIC ::  wpt_sgs_av  !< time-averaged SGS-scale heat flux w"theta"
    ! EOC - Xu

    SAVE

    PRIVATE

!
!- Public functions
    PUBLIC                                                                                         &
       user_actions,                                                                               &
       user_check_data_output,                                                                     &
       user_check_data_output_pr,                                                                  &
       user_check_data_output_ts,                                                                  &
       user_check_parameters,                                                                      &
       user_data_output_2d,                                                                        &
       user_data_output_3d,                                                                        &
       user_define_netcdf_grid,                                                                    &
       user_header,                                                                                &
       user_init,                                                                                  &
       user_init_arrays,                                                                           &
       user_last_actions,                                                                          &
       user_parin,                                                                                 &
       user_rrd_global,                                                                            &
       user_rrd_local,                                                                             &
       user_statistics,                                                                            &
       user_3d_data_averaging,                                                                     &
       user_wrd_global,                                                                            &
       user_wrd_local


!
!- Public parameters, constants and initial values
   PUBLIC                                                                                          &
      user_module_enabled

    INTERFACE user_parin
       MODULE PROCEDURE user_parin
    END INTERFACE user_parin

    INTERFACE user_check_parameters
       MODULE PROCEDURE user_check_parameters
    END INTERFACE user_check_parameters

    INTERFACE user_check_data_output_ts
       MODULE PROCEDURE user_check_data_output_ts
    END INTERFACE user_check_data_output_ts

    INTERFACE user_check_data_output_pr
       MODULE PROCEDURE user_check_data_output_pr
    END INTERFACE user_check_data_output_pr

    INTERFACE user_check_data_output
       MODULE PROCEDURE user_check_data_output
    END INTERFACE user_check_data_output

    INTERFACE user_define_netcdf_grid
       MODULE PROCEDURE user_define_netcdf_grid
    END INTERFACE user_define_netcdf_grid

    INTERFACE user_init
       MODULE PROCEDURE user_init
    END INTERFACE user_init

    INTERFACE user_init_arrays
       MODULE PROCEDURE user_init_arrays
    END INTERFACE user_init_arrays

    INTERFACE user_header
       MODULE PROCEDURE user_header
    END INTERFACE user_header

    INTERFACE user_actions
       MODULE PROCEDURE user_actions
       MODULE PROCEDURE user_actions_ij
    END INTERFACE user_actions

    INTERFACE user_3d_data_averaging
       MODULE PROCEDURE user_3d_data_averaging
    END INTERFACE user_3d_data_averaging

    INTERFACE user_data_output_2d
       MODULE PROCEDURE user_data_output_2d
    END INTERFACE user_data_output_2d

    INTERFACE user_data_output_3d
       MODULE PROCEDURE user_data_output_3d
    END INTERFACE user_data_output_3d

    INTERFACE user_statistics
       MODULE PROCEDURE user_statistics
    END INTERFACE user_statistics

    INTERFACE user_rrd_global
       MODULE PROCEDURE user_rrd_global_ftn
       MODULE PROCEDURE user_rrd_global_mpi
    END INTERFACE user_rrd_global

    INTERFACE user_rrd_local
       MODULE PROCEDURE user_rrd_local_ftn
       MODULE PROCEDURE user_rrd_local_mpi
    END INTERFACE user_rrd_local

    INTERFACE user_wrd_global
       MODULE PROCEDURE user_wrd_global
    END INTERFACE user_wrd_global

    INTERFACE user_wrd_local
       MODULE PROCEDURE user_wrd_local
    END INTERFACE user_wrd_local

    INTERFACE user_last_actions
       MODULE PROCEDURE user_last_actions
    END INTERFACE user_last_actions


 CONTAINS


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Parin for &user_parameters for user module
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_parin

    CHARACTER (LEN=80) ::  line  !< string containing the last line read from namelist file

    INTEGER(iwp) ::  i          !<
    INTEGER(iwp) ::  io_status  !< status after reading the namelist file
    INTEGER(iwp) ::  j          !<

    LOGICAL ::  switch_off_module = .FALSE.  !< local namelist parameter to switch off the module
                                             !< although the respective module namelist appears in
                                             !< the namelist file

    NAMELIST /user_parameters/  data_output_masks_user,                                            &
                                data_output_pr_user,                                               &
                                data_output_user,                                                  &
                                region,                                                            &
                                switch_off_module

!
!-- Next statement is to avoid compiler warnings about unused variables. Please remove in case
!-- that you are using them.
    IF ( dots_num_palm == 0  .OR.  dots_num_user == 0  .OR.  user_idummy == 0  .OR.                &
         user_rdummy == 0.0_wp )  CONTINUE

!
!-- Set revision number of this default interface version. It will be checked within the main
!-- program (palm). Please change the revision number in case that the current revision does not
!-- match with previous revisions (e.g. if routines have been added/deleted or if parameter lists
!-- in subroutines have been changed).
    user_interface_current_revision = 'r4495'

!
!-- Position the namelist-file at the beginning (it has already been opened in parin), and try to
!-- read (find) a namelist named "user_parameters".
    REWIND ( 11 )
    READ( 11, user_parameters, IOSTAT=io_status )

!
!-- Actions depending on the READ status
    IF ( io_status == 0 )  THEN
!
!--    User namelist found and correctly read. Set default module switch to true. This activates
!--    calls of the user-interface subroutines.
       IF ( .NOT. switch_off_module )  user_module_enabled = .TRUE.

    ELSEIF ( io_status > 0 )  THEN
!
!--    User namelist was found, but contained errors. Print an error message containing the line
!--    that caused the problem
       BACKSPACE( 11 )
       READ( 11 , '(A)') line
       CALL parin_fail_message( 'user_parameters', line )

    ENDIF

!
!-- Determine the number of user-defined profiles and append them to the standard data output
!-- (data_output_pr)
    IF ( user_module_enabled )  THEN
       IF ( data_output_pr_user(1) /= ' ' )  THEN
          i = 1
          DO WHILE ( data_output_pr(i) /= ' '  .AND.  i <= 200 )
             i = i + 1
          ENDDO
          j = 1
          DO WHILE ( data_output_pr_user(j) /= ' '  .AND.  j <= 300 )
             data_output_pr(i) = data_output_pr_user(j)
             max_pr_user_tmp   = max_pr_user_tmp + 1
             i = i + 1
             j = j + 1
          ENDDO
       ENDIF
    ENDIF


 END SUBROUTINE user_parin


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Check &userpar control parameters and deduce further quantities.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_check_parameters

!
!-- Here the user may add code to check the validity of further &userpar control parameters or
!-- deduce further quantities.


 END SUBROUTINE user_check_parameters


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Set module-specific timeseries units and labels
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_check_data_output_ts( dots_max, dots_num, dots_label, dots_unit )

    INTEGER(iwp),      INTENT(IN)     ::  dots_max  !<
    INTEGER(iwp),      INTENT(INOUT)  ::  dots_num  !<

    CHARACTER(LEN=*), DIMENSION(dots_max), INTENT(INOUT)  ::  dots_label  !<
    CHARACTER(LEN=*), DIMENSION(dots_max), INTENT(INOUT)  ::  dots_unit   !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
    IF ( dots_num == 0  .OR.  dots_label(1)(1:1) == ' '  .OR.  dots_unit(1)(1:1) == ' ' )  CONTINUE

!
!-- Sample for user-defined time series:
!-- For each time series quantity you have to give a label and a unit, which will be used for the
!-- NetCDF file. They must not contain more than seven characters. The value of dots_num has to be
!-- increased by the number of new time series quantities. Its old value has to be stored in
!-- dots_num_palm. See routine user_statistics on how to calculate and output these quantities.

!    dots_num_palm = dots_num

!    dots_num = dots_num + 1
!    dots_num_user = dots_num_user + 1
!    dots_label(dots_num) = 'abs_umx'
!    dots_unit(dots_num)  = 'm/s'

!    dots_num = dots_num + 1
!    dots_num_user = dots_num_user + 1
!    dots_label(dots_num) = 'abs_vmx'
!    dots_unit(dots_num)  = 'm/s'


 END SUBROUTINE user_check_data_output_ts


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Set the unit of user defined profile output quantities. For those variables not recognized by the
!> user, the parameter unit is set to "illegal", which tells the calling routine that the
!> output variable is not defined and leads to a program abort.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_check_data_output_pr( variable, var_count, unit, dopr_unit )


    USE profil_parameter


    CHARACTER (LEN=*) ::  unit      !<
    CHARACTER (LEN=*) ::  variable  !<
    CHARACTER (LEN=*) ::  dopr_unit !< local value of dopr_unit

    INTEGER(iwp) ::  user_pr_index  !<
    INTEGER(iwp) ::  var_count      !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
    IF ( unit(1:1) == ' '  .OR.  dopr_unit(1:1) == ' '  .OR.  var_count == 0 )  CONTINUE

    SELECT CASE ( TRIM( variable ) )

!
!--    Uncomment and extend the following lines, if necessary.
!--    Add additional CASE statements depending on the number of quantities for which profiles are
!--    to be calculated. The respective calculations to be performed have to be added in routine
!--    user_statistics. The quantities are (internally) identified by a user-profile-number
!--    (see variable "user_pr_index" below). The first user-profile must be assigned the number
!--    "pr_palm+1", the second one "pr_palm+2", etc. The respective user-profile-numbers have also
!--    to be used in routine user_statistics!

!       CASE ( 'u*v*' )                      ! quantity string as given in data_output_pr_user
!          user_pr_index = pr_palm + 1
!          dopr_index(var_count)  = user_pr_index    ! quantities' user-profile-number
!          dopr_unit = 'm2/s2'  ! quantity unit
!          unit = dopr_unit
!          hom(:,2,user_pr_index,:) = SPREAD( zu, 2, statistic_regions+1 )
!                                            ! grid on which the quantity is defined (use zu or zw)
!

       CASE DEFAULT
          unit = 'illegal'

    END SELECT


 END SUBROUTINE user_check_data_output_pr


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Set the unit of user defined output quantities. For those variables not recognized by the user,
!> the parameter unit is set to "illegal", which tells the calling routine that the output variable
!> is not defined and leads to a program abort.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_check_data_output( variable, unit )


    CHARACTER (LEN=*) ::  unit      !<
    CHARACTER (LEN=*) ::  variable  !<


    SELECT CASE ( TRIM( variable ) )

!
!--    Uncomment and extend the following lines, if necessary
!       CASE ( 'u2' )
!          unit = 'm2/s2'
!
!       CASE ( 'u*v*' )
!          unit = 'm2/s2'
!
       ! BOC - maas
       CASE ( 'u_c' )
          unit = 'm2/s2'

       CASE ( 'v_c' )
          unit = 'm2/s2'

       CASE ( 'w_c' )
          unit = 'm2/s2'

       CASE ( 'uu_c' )
          unit = 'm2/s2'

       CASE ( 'uv_c' )
          unit = 'm2/s2'

       CASE ( 'uw_c' )
          unit = 'm2/s2'

       CASE ( 'vv_c' )
          unit = 'm2/s2'

       CASE ( 'vw_c' )
          unit = 'm2/s2'

       CASE ( 'ww_c' )
          unit = 'm2/s2'

       CASE ( 'uuu_c' )
         unit = 'm3/s3'

       CASE ( 'uuv_c' )
          unit = 'm3/s3'

       CASE ( 'uuw_c' )
          unit = 'm3/s3'

       CASE ( 'uvv_c' )
          unit = 'm3/s3'

       CASE ( 'uww_c' )
          unit = 'm3/s3'

       CASE ( 'vvv_c' )
          unit = 'm3/s3'

       CASE ( 'vvw_c' )
          unit = 'm3/s3'

       CASE ( 'vww_c' )
          unit = 'm3/s3'

       CASE ( 'www_c' )
          unit = 'm3/s3'

       CASE ( 'utau11' )
          unit = 'm3/s3'

       CASE ( 'utau12' )
          unit = 'm3/s3'

       CASE ( 'utau13' )
          unit = 'm3/s3'

       CASE ( 'vtau12' )
          unit = 'm3/s3'

       CASE ( 'vtau22' )
          unit = 'm3/s3'

       CASE ( 'vtau23' )
          unit = 'm3/s3'

       CASE ( 'wtau13' )
          unit = 'm3/s3'

       CASE ( 'wtau23' )
          unit = 'm3/s3'

       CASE ( 'wtau33' )
          unit = 'm3/s3'

       CASE ( 'pu_c' )
          unit = 'W/m2'

       CASE ( 'pv_c' )
          unit = 'W/m2'

       CASE ( 'pw_c' )
          unit = 'W/m2'

       CASE ( 'buo' )
          unit = 'Km/s'

       CASE ( 'tauijSij' )
          unit = 'm2/s3'

       CASE ( 'Ptw' )
          unit = 'm2/s3'

       CASE ( 'Pwtm' )
          unit = 'm2/s3'
       ! EOC - maas


       ! BOC - Xu
       CASE ( 'wu_sgs' )
          unit = 'm2/s2'

       CASE ( 'wv_sgs' )
          unit = 'm2/s2'

       CASE ( 'wpt_sgs' )
          unit = 'K*m/s'
       ! EOC - Xu

       CASE DEFAULT
          unit = 'illegal'

    END SELECT


 END SUBROUTINE user_check_data_output


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Initialize user-defined arrays
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_init_arrays

 ! BOC - Xu
    INTEGER(iwp) :: i       !< loop index
    INTEGER(iwp) :: j       !< loop index
    INTEGER(iwp) :: region  !< index for loop over statistic regions

!
!-- Allocate user-defined arrays and set flags for statistic regions.
!-- Sample for user-defined output

    ! BOC - maas
    ALLOCATE( u_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( v_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( w_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uu_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uv_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uw_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vv_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vw_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( ww_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uuu_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uuv_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uuw_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uvv_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( uww_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vvv_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vvw_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vww_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( www_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( utau11(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( utau12(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( utau13(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vtau12(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vtau22(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( vtau23(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( wtau13(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( wtau23(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( wtau33(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( pu_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( pv_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( pw_c(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( buo(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( tauijSij(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( Ptw(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( Pwtm(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ! EOC - maas

    ALLOCATE( wu_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( wv_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
    ALLOCATE( wpt_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )

!
!-- Example for defining a statistic region:
!-- ATTENTION: rmask = 0 is required at the ghost boundaries to guarantee correct statistic
!--            evaluations (otherwise ghost points would be counted twice). This setting has
!--            already been cared for in routine init_3d_model. Please don't set the ghost points
!--            /= 0. i.e. run the following loop only over nxl,nxr and nys,nyn.
    !IF ( statistic_regions >= 1 )  THEN
    !   region = 1
    !
    !   rmask(:,:,region) = 0.0_wp
    !   DO  i = nxl, nxr
    !      IF ( i >= INT( 0.25 * nx ) .AND. i <= INT( 0.75 * nx ) )  THEN
    !         DO  j = nys, nyn
    !            IF ( i >= INT( 0.25 * ny ) .AND. i <= INT( 0.75 * ny ) )  THEN
    !               rmask(j,i,region) = 1.0_wp
    !            ENDIF
    !         ENDDO
    !      ENDIF
    !   ENDDO
    !ENDIF
 ! EOC - Xu

 END SUBROUTINE user_init_arrays


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Execution of user-defined initializing actions
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_init


!    CHARACTER(LEN=20) :: field_char  !<
!
!-- Here the user-defined initializing actions follow:
!-- Sample for user-defined output
!    ustvst = 0.0_wp

  ! BOC - Xu
  u_c      = 0.0_wp
  v_c      = 0.0_wp
  w_c      = 0.0_wp
  uu_c     = 0.0_wp
  uv_c     = 0.0_wp
  uw_c     = 0.0_wp
  vv_c     = 0.0_wp
  vw_c     = 0.0_wp
  ww_c     = 0.0_wp
  uuu_c    = 0.0_wp
  uuv_c    = 0.0_wp
  uuw_c    = 0.0_wp
  uvv_c    = 0.0_wp
  uww_c    = 0.0_wp
  vvv_c    = 0.0_wp
  vvw_c    = 0.0_wp
  vww_c    = 0.0_wp
  www_c    = 0.0_wp
  utau11   = 0.0_wp
  utau12   = 0.0_wp
  utau13   = 0.0_wp
  vtau12   = 0.0_wp
  vtau22   = 0.0_wp
  vtau23   = 0.0_wp
  wtau13   = 0.0_wp
  wtau23   = 0.0_wp
  wtau33   = 0.0_wp
  pu_c     = 0.0_wp
  pv_c     = 0.0_wp
  pw_c     = 0.0_wp
  buo      = 0.0_wp
  tauijSij = 0.0_wp
  Ptw      = 0.0_wp
  Pwtm     = 0.0_wp

  wu_sgs   = 0.0_wp
  wv_sgs   = 0.0_wp
  wpt_sgs  = 0.0_wp
  ! EOC - Xu

 END SUBROUTINE user_init


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Set the grids on which user-defined output quantities are defined. Allowed values for grid_x are
!> "x" and "xu", for grid_y "y" and "yv", and for grid_z "zu" and "zw".
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_define_netcdf_grid( variable, found, grid_x, grid_y, grid_z )


    CHARACTER (LEN=*) ::  grid_x     !<
    CHARACTER (LEN=*) ::  grid_y     !<
    CHARACTER (LEN=*) ::  grid_z     !<
    CHARACTER (LEN=*) ::  variable   !<

    LOGICAL ::  found   !<


    SELECT CASE ( TRIM( variable ) )

!
!--    Uncomment and extend the following lines, if necessary
!       CASE ( 'u2', 'u2_xy', 'u2_xz', 'u2_yz' )
!          found  = .TRUE.
!          grid_x = 'xu'
!          grid_y = 'y'
!          grid_z = 'zu'

!       CASE ( 'u*v*', 'u*v*_xy', 'u*v*_xz', 'u*v*_yz' )
!          found  = .TRUE.
!          grid_x = 'x'
!          grid_y = 'y'
!          grid_z = 'zu'

       ! BOC - maas
       CASE ( 'u_c', 'u_c_xy', 'u_c_xz', 'u_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'v_c', 'v_c_xy', 'v_c_xz', 'v_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'w_c', 'w_c_xy', 'w_c_xz', 'w_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uu_c', 'uu_c_xy', 'uu_c_xz', 'uu_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uv_c', 'uv_c_xy', 'uv_c_xz', 'uv_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uw_c', 'uw_c_xy', 'uw_c_xz', 'uw_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vv_c', 'vv_c_xy', 'vv_c_xz', 'vv_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vw_c', 'vw_c_xy', 'vw_c_xz', 'vw_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'ww_c', 'ww_c_xy', 'ww_c_xz', 'ww_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uuu_c', 'uuu_c_xy', 'uuu_c_xz', 'uuu_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uuv_c', 'uuv_c_xy', 'uuv_c_xz', 'uuv_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uuw_c', 'uuw_c_xy', 'uuw_c_xz', 'uuw_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uvv_c', 'uvv_c_xy', 'uvv_c_xz', 'uvv_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'uww_c', 'uww_c_xy', 'uww_c_xz', 'uww_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vvv_c', 'vvv_c_xy', 'vvv_c_xz', 'vvv_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vvw_c', 'vvw_c_xy', 'vvw_c_xz', 'vvw_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vww_c', 'vww_c_xy', 'vww_c_xz', 'vww_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'www_c', 'www_c_xy', 'www_c_xz', 'www_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'utau11', 'utau11_xy', 'utau11_xz', 'utau11_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'utau12', 'utau12_xy', 'utau12_xz', 'utau12_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'utau13', 'utau13_xy', 'utau13_xz', 'utau13_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vtau12', 'vtau12_xy', 'vtau12_xz', 'vtau12_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vtau22', 'vtau22_xy', 'vtau22_xz', 'vtau22_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'vtau23', 'vtau23_xy', 'vtau23_xz', 'vtau23_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'wtau13', 'wtau13_xy', 'wtau13_xz', 'wtau13_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'wtau23', 'wtau23_xy', 'wtau23_xz', 'wtau23_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'wtau33', 'wtau33_xy', 'wtau33_xz', 'wtau33_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'pu_c', 'pu_c_xy', 'pu_c_xz', 'pu_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'pv_c', 'pv_c_xy', 'pv_c_xz', 'pv_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'pw_c', 'pw_c_xy', 'pw_c_xz', 'pw_c_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'buo', 'buo_xy', 'buo_xz', 'buo_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'tauijSij', 'tauijSij_xy', 'tauijSij_xz', 'tauijSij_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'Ptw', 'Ptw_xy', 'Ptw_xz', 'Ptw_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'

       CASE ( 'Pwtm', 'Pwtm_xy', 'Pwtm_xz', 'Pwtm_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zu'
       ! EOC - maas

       ! BOC - Xu
       CASE ( 'wu_sgs', 'wu_sgs_xy', 'wu_sgs_xz', 'wu_sgs_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zw'

       CASE ( 'wv_sgs', 'wv_sgs_xy', 'wv_sgs_xz', 'wv_sgs_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zw'

       CASE ( 'wpt_sgs', 'wpt_sgs_xy', 'wpt_sgs_xz', 'wpt_sgs_yz' )
          found  = .TRUE.
          grid_x = 'x'
          grid_y = 'y'
          grid_z = 'zw'
       ! EOC - Xu

       CASE DEFAULT
          found  = .FALSE.
          grid_x = 'none'
          grid_y = 'none'
          grid_z = 'none'

    END SELECT


 END SUBROUTINE user_define_netcdf_grid




!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Print a header with user-defined information.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_header( io )


    INTEGER(iwp) ::  i   !<
    INTEGER(iwp) ::  io  !<

!
!-- If no user-defined variables are read from the namelist-file, no information will be printed.
    IF ( .NOT. user_module_enabled )  THEN
       WRITE ( io, 100 )
       RETURN
    ENDIF

!
!-- Printing the information.
    WRITE ( io, 110 )

    IF ( statistic_regions /= 0 )  THEN
       WRITE ( io, 200 )
       DO  i = 0, statistic_regions
          WRITE ( io, 201 )  i, region(i)
       ENDDO
    ENDIF

!
!-- Format-descriptors
100 FORMAT (//' *** no user-defined variables found'/)
110 FORMAT (//1X,78('#') // ' User-defined variables and actions:' /                               &
            ' -----------------------------------'//)
200 FORMAT (' Output of profiles and time series for following regions:' /)
201 FORMAT (4X,'Region ',I1,':   ',A)


 END SUBROUTINE user_header


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Call for all grid points
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_actions( location )

    USE arrays_3d,                                                                              &
        ONLY:  ddzu

    USE grid_variables,                                                                         &
        ONLY:  ddx, ddy

    CHARACTER(LEN=*) ::  location  !<

    INTEGER(iwp) ::  i  !<
    INTEGER(iwp) ::  j  !<
    INTEGER(iwp) ::  k  !<

    ! BOC - maas
    REAL(wp) ::  dudx      !< Gradient of u-component in x-direction
    REAL(wp) ::  dudy      !< Gradient of u-component in y-direction
    REAL(wp) ::  dudz      !< Gradient of u-component in z-direction

    REAL(wp) ::  dvdx      !< Gradient of v-component in x-direction
    REAL(wp) ::  dvdy      !< Gradient of v-component in y-direction
    REAL(wp) ::  dvdz      !< Gradient of v-component in z-direction

    REAL(wp) ::  dwdx      !< Gradient of w-component in x-direction
    REAL(wp) ::  dwdy      !< Gradient of w-component in y-direction
    REAL(wp) ::  dwdz      !< Gradient of w-component in z-direction

    REAL(wp) ::  tau11      !< xx shear stress
    REAL(wp) ::  tau12      !< xy shear stress
    REAL(wp) ::  tau13      !< xz shear stress
    REAL(wp) ::  tau22      !< yy shear stress
    REAL(wp) ::  tau23      !< yz shear stress
    REAL(wp) ::  tau33      !< zz shear stress
    ! EOC - maas

    CALL cpu_log( log_point(24), 'user_actions', 'start' )

!
!-- Here the user-defined actions follow. No calls for single grid points are allowed at locations
!-- before and after the timestep, since these calls are not within an i,j-loop
    SELECT CASE ( location )

       CASE ( 'before_timestep' )
!
!--       Enter actions to be done before every timestep here

       CASE ( 'before_prognostic_equations' )
!
!--       Enter actions to be done before all prognostic equations here

       CASE ( 'after_integration' )
!
!--       Enter actions to be done after every time integration (before data output)
!--       Sample for user-defined output:
!          DO  i = nxlg, nxrg
!             DO  j = nysg, nyng
!                DO  k = nzb, nzt
!                   u2(k,j,i) = u(k,j,i)**2
!                ENDDO
!             ENDDO
!          ENDDO
!          DO  i = nxlg, nxr
!             DO  j = nysg, nyn
!                DO  k = nzb, nzt+1
!                   ustvst(k,j,i) =  &
!                      ( 0.5_wp * ( u(k,j,i) + u(k,j,i+1) ) - hom(k,1,1,0) ) *                      &
!                      ( 0.5_wp * ( v(k,j,i) + v(k,j+1,i) ) - hom(k,1,2,0) )
!                ENDDO
!             ENDDO
!          ENDDO

          ! BOC - Xu
          DO  i = nxl, nxr
             DO  j = nys, nyn
                DO  k = nzb+1, nzt

                   ! BOC - maas
                   u_c(k,j,i) = ( 0.5_wp * ( u(k,j,i) + u(k,j,i+1) ) )
                   v_c(k,j,i) = ( 0.5_wp * ( v(k,j,i) + v(k,j+1,i) ) )
                   w_c(k,j,i) = ( 0.5_wp * ( w(k-1,j,i) + w(k,j,i) ) )

                   uu_c(k,j,i) = u_c(k,j,i)*u_c(k,j,i)
                   uv_c(k,j,i) = u_c(k,j,i)*v_c(k,j,i)
                   uw_c(k,j,i) = u_c(k,j,i)*w_c(k,j,i)
                   vv_c(k,j,i) = v_c(k,j,i)*v_c(k,j,i)
                   vw_c(k,j,i) = v_c(k,j,i)*w_c(k,j,i)
                   ww_c(k,j,i) = w_c(k,j,i)*w_c(k,j,i)

                   uuu_c(k,j,i) = u_c(k,j,i)*u_c(k,j,i)*u_c(k,j,i)
                   uuv_c(k,j,i) = u_c(k,j,i)*u_c(k,j,i)*v_c(k,j,i)
                   uuw_c(k,j,i) = u_c(k,j,i)*u_c(k,j,i)*w_c(k,j,i)
                   uvv_c(k,j,i) = u_c(k,j,i)*v_c(k,j,i)*v_c(k,j,i)
                   uww_c(k,j,i) = u_c(k,j,i)*w_c(k,j,i)*w_c(k,j,i)
                   vvv_c(k,j,i) = v_c(k,j,i)*v_c(k,j,i)*v_c(k,j,i)
                   vvw_c(k,j,i) = v_c(k,j,i)*v_c(k,j,i)*w_c(k,j,i)
                   vww_c(k,j,i) = v_c(k,j,i)*w_c(k,j,i)*w_c(k,j,i)
                   www_c(k,j,i) = w_c(k,j,i)*w_c(k,j,i)*w_c(k,j,i)

                   dudx =           ( u(k,j,i+1) - u(k,j,i)     ) * ddx
                   dudy = 0.25_wp * ( u(k,j+1,i) + u(k,j+1,i+1) - u(k,j-1,i) - u(k,j-1,i+1) ) * ddy
                   dudz = 0.5_wp  * ( u(k+1,j,i) + u(k+1,j,i+1) - u(k-1,j,i) - u(k-1,j,i+1) ) * dd2zu(k)

                   dvdx = 0.25_wp * ( v(k,j,i+1) + v(k,j+1,i+1) - v(k,j,i-1) - v(k,j+1,i-1) ) * ddx
                   dvdy =           ( v(k,j+1,i) - v(k,j,i)     ) * ddy
                   dvdz = 0.5_wp  * ( v(k+1,j,i) + v(k+1,j+1,i) - v(k-1,j,i) - v(k-1,j+1,i) ) * dd2zu(k)

                   dwdx = 0.25_wp * ( w(k,j,i+1) + w(k-1,j,i+1) - w(k,j,i-1) - w(k-1,j,i-1) ) * ddx
                   dwdy = 0.25_wp * ( w(k,j+1,i) + w(k-1,j+1,i) - w(k,j-1,i) - w(k-1,j-1,i) ) * ddy
                   dwdz =           ( w(k,j,i)   - w(k-1,j,i)   ) * ddzw(k)

                   tau11 = km(k,j,i) * (dudx + dudx)
                   tau12 = km(k,j,i) * (dudy + dvdx)
                   tau13 = km(k,j,i) * (dudz + dwdx)
                   tau22 = km(k,j,i) * (dvdy + dvdy)
                   tau23 = km(k,j,i) * (dvdz + dwdy)
                   tau33 = km(k,j,i) * (dwdz + dwdz)

                   utau11(k,j,i) = u_c(k,j,i) * tau11
                   utau12(k,j,i) = u_c(k,j,i) * tau12
                   utau13(k,j,i) = u_c(k,j,i) * tau13
                   vtau12(k,j,i) = v_c(k,j,i) * tau12
                   vtau22(k,j,i) = v_c(k,j,i) * tau22
                   vtau23(k,j,i) = v_c(k,j,i) * tau23
                   wtau13(k,j,i) = w_c(k,j,i) * tau13
                   wtau23(k,j,i) = w_c(k,j,i) * tau23
                   wtau33(k,j,i) = w_c(k,j,i) * tau33

                   pu_c(k,j,i) = p(k,j,i) * u_c(k,j,i)
                   pv_c(k,j,i) = p(k,j,i) * v_c(k,j,i)
                   pw_c(k,j,i) = p(k,j,i) * w_c(k,j,i)

                   buo(k,j,i) = g / ref_state(k) * ( pt(k,j,i) - ref_state(k) ) * w_c(k,j,i)

                   tauijSij(k,j,i) = tau11 * dudx + tau12 * dudy + tau13 * dudz                    &
                                   + tau12 * dvdx + tau22 * dvdy + tau23 * dvdz                    &
                                   + tau13 * dwdx + tau23 * dwdy + tau33 * dwdz

                   Ptw(k,j,i) = u_c(k,j,i) * ( mflx_sw(k) - mflx_sw(k-1) ) * ddzw(k)               &
                              + v_c(k,j,i) * ( mfly_sw(k) - mfly_sw(k-1) ) * ddzw(k)               &
                              + w_c(k,j,i) * ( ( mflx_sw(k)   - mflx_sw(k)                         &
                                               + mflx_sw(k-1) - mflx_sw(k-1) ) * ddx               &
                                             + ( mfly_sw(k)   - mfly_sw(k)                         &
                                               + mfly_sw(k-1) - mfly_sw(k-1) ) * ddy               &
                                             ) * 0.25_wp
                   ! BOC - Xu
                   IF ( wind_turbine ) THEN
                      Pwtm(k,j,i) = u_c(k,j,i) * tend_wtm_x(k,j,i) +                               &
                                    v_c(k,j,i) * tend_wtm_y(k,j,i) +                               &
                                    w_c(k,j,i) * tend_wtm_z(k,j,i)
                   ELSE
                      Pwtm(k,j,i) = 0.0_wp
                   ENDIF
                   ! EOC - Xu
                   ! EOC - maas

                   wu_sgs(k,j,i) =   &
                                                  - 0.25_wp * (                                    &
                                  km(k,j,i) + km(k+1,j,i) + km(k,j,i-1) + km(k+1,j,i-1)            &
                                                              ) * (                                &
                                      ( u(k+1,j,i) - u(k,j,i)   ) * ddzu(k+1)                      &
                                    + ( w(k,j,i)   - w(k,j,i-1) ) * ddx                            &
                                                                  )                                &
                                            * rho_air_zw(k)                                        &
                                            * momentumflux_output_conversion(k)
                   wv_sgs(k,j,i) =   &
                                                  - 0.25_wp * (                                    &
                                  km(k,j,i) + km(k+1,j,i) + km(k,j-1,i) + km(k+1,j-1,i)            &
                                                              ) * (                                &
                                      ( v(k+1,j,i) - v(k,j,i)   ) * ddzu(k+1)                      &
                                    + ( w(k,j,i)   - w(k,j-1,i) ) * ddy                            &
                                                                  )                                &
                                            * rho_air_zw(k)                                        &
                                            * momentumflux_output_conversion(k)

                   wpt_sgs(k,j,i) =  &
                                                  - 0.5_wp * ( kh(k,j,i) + kh(k+1,j,i) )           &
                                               * ( pt(k+1,j,i) - pt(k,j,i) )                       &
                                               * rho_air_zw(k)                                     &
                                               * heatflux_output_conversion(k)                     &
                                               * ddzu(k+1)
                ENDDO
             ENDDO
          ENDDO
          ! EOC - Xu

       CASE ( 'after_timestep' )
!
!--       Enter actions to be done after every timestep here


       CASE ( 'u-tendency' )
!
!--       Enter actions to be done in the u-tendency term here


       CASE ( 'v-tendency' )


       CASE ( 'w-tendency' )


       CASE ( 'pt-tendency' )


       CASE ( 'sa-tendency' )


       CASE ( 'e-tendency' )


       CASE ( 'q-tendency' )


       CASE ( 's-tendency' )


       CASE DEFAULT
          CONTINUE

    END SELECT

    CALL cpu_log( log_point(24), 'user_actions', 'stop' )

 END SUBROUTINE user_actions


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Call for grid point i,j
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_actions_ij( i, j, location )


    CHARACTER(LEN=*) ::  location  !<

    INTEGER(iwp) ::  i  !<
    INTEGER(iwp) ::  j  !<

!
!-- Here the user-defined actions follow
    SELECT CASE ( location )

       CASE ( 'u-tendency' )

!
!--       Next line is to avoid compiler warning about unused variables. Please remove.
          IF ( i == 0  .OR.  j == 0 )  CONTINUE

!
!--       Enter actions to be done in the u-tendency term here


       CASE ( 'v-tendency' )


       CASE ( 'w-tendency' )


       CASE ( 'pt-tendency' )


       CASE ( 'sa-tendency' )


       CASE ( 'e-tendency' )


       CASE ( 'q-tendency' )


       CASE ( 's-tendency' )


       CASE DEFAULT
          CONTINUE

    END SELECT

 END SUBROUTINE user_actions_ij


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Sum up and time-average user-defined output quantities as well as allocate the array necessary
!> for storing the average.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_3d_data_averaging( mode, variable )


    CHARACTER(LEN=*) ::  mode      !<
    CHARACTER(LEN=*) ::  variable  !<

    INTEGER(iwp) ::  i  !<
    INTEGER(iwp) ::  j  !<
    INTEGER(iwp) ::  k  !<

    IF ( mode == 'allocate' )  THEN

       SELECT CASE ( TRIM( variable ) )

!
!--       Uncomment and extend the following lines, if necessary.
!--       The arrays for storing the user defined quantities (here u2_av) have to be declared and
!--       defined by the user!
!--       Sample for user-defined output:
!          CASE ( 'u2' )
!             IF ( .NOT. ALLOCATED( u2_av ) )  THEN
!                ALLOCATE( u2_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
!             ENDIF
!             u2_av = 0.0_wp

          ! BOC - maas
          CASE ( 'u_c' )
            IF ( .NOT. ALLOCATED( u_c_av ) )  THEN
               ALLOCATE( u_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            u_c_av = 0.0_wp

          CASE ( 'v_c' )
            IF ( .NOT. ALLOCATED( v_c_av ) )  THEN
               ALLOCATE( v_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            v_c_av = 0.0_wp

          CASE ( 'w_c' )
            IF ( .NOT. ALLOCATED( w_c_av ) )  THEN
               ALLOCATE( w_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            w_c_av = 0.0_wp

          CASE ( 'uu_c' )
            IF ( .NOT. ALLOCATED( uu_c_av ) )  THEN
               ALLOCATE( uu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uu_c_av = 0.0_wp

          CASE ( 'uv_c' )
            IF ( .NOT. ALLOCATED( uv_c_av ) )  THEN
               ALLOCATE( uv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uv_c_av = 0.0_wp

          CASE ( 'uw_c' )
            IF ( .NOT. ALLOCATED( uw_c_av ) )  THEN
               ALLOCATE( uw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uw_c_av = 0.0_wp

          CASE ( 'vv_c' )
            IF ( .NOT. ALLOCATED( vv_c_av ) )  THEN
               ALLOCATE( vv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vv_c_av = 0.0_wp

          CASE ( 'vw_c' )
            IF ( .NOT. ALLOCATED( vw_c_av ) )  THEN
               ALLOCATE( vw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vw_c_av = 0.0_wp

          CASE ( 'ww_c' )
            IF ( .NOT. ALLOCATED( ww_c_av ) )  THEN
               ALLOCATE( ww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            ww_c_av = 0.0_wp

          CASE ( 'uuu_c' )
            IF ( .NOT. ALLOCATED( uuu_c_av ) )  THEN
               ALLOCATE( uuu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uuu_c_av = 0.0_wp

          CASE ( 'uuv_c' )
            IF ( .NOT. ALLOCATED( uuv_c_av ) )  THEN
               ALLOCATE( uuv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uuv_c_av = 0.0_wp

          CASE ( 'uuw_c' )
            IF ( .NOT. ALLOCATED( uuw_c_av ) )  THEN
               ALLOCATE( uuw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uuw_c_av = 0.0_wp

          CASE ( 'uvv_c' )
            IF ( .NOT. ALLOCATED( uvv_c_av ) )  THEN
               ALLOCATE( uvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uvv_c_av = 0.0_wp

          CASE ( 'uww_c' )
            IF ( .NOT. ALLOCATED( uww_c_av ) )  THEN
               ALLOCATE( uww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            uww_c_av = 0.0_wp

          CASE ( 'vvv_c' )
            IF ( .NOT. ALLOCATED( vvv_c_av ) )  THEN
               ALLOCATE( vvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vvv_c_av = 0.0_wp

          CASE ( 'vvw_c' )
            IF ( .NOT. ALLOCATED( vvw_c_av ) )  THEN
               ALLOCATE( vvw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vvw_c_av = 0.0_wp

          CASE ( 'vww_c' )
            IF ( .NOT. ALLOCATED( vww_c_av ) )  THEN
               ALLOCATE( vww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vww_c_av = 0.0_wp

          CASE ( 'www_c' )
            IF ( .NOT. ALLOCATED( www_c_av ) )  THEN
               ALLOCATE( www_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            www_c_av = 0.0_wp

          CASE ( 'utau11' )
            IF ( .NOT. ALLOCATED( utau11_av ) )  THEN
               ALLOCATE( utau11_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            utau11_av = 0.0_wp

          CASE ( 'utau12' )
            IF ( .NOT. ALLOCATED( utau12_av ) )  THEN
               ALLOCATE( utau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            utau12_av = 0.0_wp

          CASE ( 'utau13' )
            IF ( .NOT. ALLOCATED( utau13_av ) )  THEN
               ALLOCATE( utau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            utau13_av = 0.0_wp

          CASE ( 'vtau12' )
            IF ( .NOT. ALLOCATED( vtau12_av ) )  THEN
               ALLOCATE( vtau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vtau12_av = 0.0_wp

          CASE ( 'vtau22' )
            IF ( .NOT. ALLOCATED( vtau22_av ) )  THEN
               ALLOCATE( vtau22_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vtau22_av = 0.0_wp

          CASE ( 'vtau23' )
            IF ( .NOT. ALLOCATED( vtau23_av ) )  THEN
               ALLOCATE( vtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            vtau23_av = 0.0_wp

          CASE ( 'wtau13' )
            IF ( .NOT. ALLOCATED( wtau13_av ) )  THEN
               ALLOCATE( wtau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            wtau13_av = 0.0_wp

          CASE ( 'wtau23' )
            IF ( .NOT. ALLOCATED( wtau23_av ) )  THEN
               ALLOCATE( wtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            wtau23_av = 0.0_wp

          CASE ( 'wtau33' )
            IF ( .NOT. ALLOCATED( wtau33_av ) )  THEN
               ALLOCATE( wtau33_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            wtau33_av = 0.0_wp

          CASE ( 'pu_c' )
            IF ( .NOT. ALLOCATED( pu_c_av ) )  THEN
               ALLOCATE( pu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            pu_c_av = 0.0_wp

          CASE ( 'pv_c' )
            IF ( .NOT. ALLOCATED( pv_c_av ) )  THEN
               ALLOCATE( pv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            pv_c_av = 0.0_wp

          CASE ( 'pw_c' )
            IF ( .NOT. ALLOCATED( pw_c_av ) )  THEN
               ALLOCATE( pw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            pw_c_av = 0.0_wp

          CASE ( 'buo' )
            IF ( .NOT. ALLOCATED( buo_av ) )  THEN
               ALLOCATE( buo_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            buo_av = 0.0_wp

          CASE ( 'tauijSij' )
            IF ( .NOT. ALLOCATED( tauijSij_av ) )  THEN
               ALLOCATE( tauijSij_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            tauijSij_av = 0.0_wp

          CASE ( 'Ptw' )
            IF ( .NOT. ALLOCATED( Ptw_av ) )  THEN
               ALLOCATE( Ptw_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            Ptw_av = 0.0_wp

          CASE ( 'Pwtm' )
            IF ( .NOT. ALLOCATED( Pwtm_av ) )  THEN
               ALLOCATE( Pwtm_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
            ENDIF
            Pwtm_av = 0.0_wp
          ! EOC - maas

          ! BOC - Xu
          CASE ( 'wu_sgs' )
              IF ( .NOT. ALLOCATED( wu_sgs_av ) )  THEN
                 ALLOCATE( wu_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
              ENDIF
              wu_sgs_av = 0.0_wp

          CASE ( 'wv_sgs' )
              IF ( .NOT. ALLOCATED( wv_sgs_av ) )  THEN
                 ALLOCATE( wv_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
              ENDIF
              wv_sgs_av = 0.0_wp

          CASE ( 'wpt_sgs' )
              IF ( .NOT. ALLOCATED( wpt_sgs_av ) )  THEN
                 ALLOCATE( wpt_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
              ENDIF
              wpt_sgs_av = 0.0_wp
          ! EOC - Xu

          CASE DEFAULT
             CONTINUE

       END SELECT

    ELSEIF ( mode == 'sum' )  THEN

       SELECT CASE ( TRIM( variable ) )

!
!--       Uncomment and extend the following lines, if necessary.
!--       The arrays for storing the user defined quantities (here u2 and u2_av) have to be declared
!--       and defined by the user!
!--       Sample for user-defined output:
!          CASE ( 'u2' )
!             IF ( ALLOCATED( u2_av ) )  THEN
!                DO  i = nxlg, nxrg
!                   DO  j = nysg, nyng
!                      DO  k = nzb, nzt+1
!                         u2_av(k,j,i) = u2_av(k,j,i) + u2(k,j,i)
!                      ENDDO
!                   ENDDO
!                ENDDO
!             ENDIF

          ! BOC - maas
          CASE ( 'u_c' )
            IF ( ALLOCATED( u_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        u_c_av(k,j,i) = u_c_av(k,j,i) + u_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'v_c' )
            IF ( ALLOCATED( v_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        v_c_av(k,j,i) = v_c_av(k,j,i) + v_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'w_c' )
            IF ( ALLOCATED( w_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        w_c_av(k,j,i) = w_c_av(k,j,i) + w_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uu_c' )
            IF ( ALLOCATED( uu_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uu_c_av(k,j,i) = uu_c_av(k,j,i) + uu_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uv_c' )
            IF ( ALLOCATED( uv_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uv_c_av(k,j,i) = uv_c_av(k,j,i) + uv_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uw_c' )
            IF ( ALLOCATED( uw_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uw_c_av(k,j,i) = uw_c_av(k,j,i) + uw_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vv_c' )
            IF ( ALLOCATED( vv_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vv_c_av(k,j,i) = vv_c_av(k,j,i) + vv_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vw_c' )
            IF ( ALLOCATED( vw_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vw_c_av(k,j,i) = vw_c_av(k,j,i) + vw_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'ww_c' )
            IF ( ALLOCATED( ww_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        ww_c_av(k,j,i) = ww_c_av(k,j,i) + ww_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uuu_c' )
            IF ( ALLOCATED( uuu_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uuu_c_av(k,j,i) = uuu_c_av(k,j,i) + uuu_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uuv_c' )
            IF ( ALLOCATED( uuv_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uuv_c_av(k,j,i) = uuv_c_av(k,j,i) + uuv_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uuw_c' )
            IF ( ALLOCATED( uuw_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uuw_c_av(k,j,i) = uuw_c_av(k,j,i) + uuw_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uvv_c' )
            IF ( ALLOCATED( uvv_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uvv_c_av(k,j,i) = uvv_c_av(k,j,i) + uvv_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'uww_c' )
            IF ( ALLOCATED( uww_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        uww_c_av(k,j,i) = uww_c_av(k,j,i) + uww_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vvv_c' )
            IF ( ALLOCATED( vvv_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vvv_c_av(k,j,i) = vvv_c_av(k,j,i) + vvv_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vvw_c' )
            IF ( ALLOCATED( vvw_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vvw_c_av(k,j,i) = vvw_c_av(k,j,i) + vvw_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vww_c' )
            IF ( ALLOCATED( vww_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vww_c_av(k,j,i) = vww_c_av(k,j,i) + vww_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'www_c' )
            IF ( ALLOCATED( www_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        www_c_av(k,j,i) = www_c_av(k,j,i) + www_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'utau11' )
            IF ( ALLOCATED( utau11_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        utau11_av(k,j,i) = utau11_av(k,j,i) + utau11(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'utau12' )
            IF ( ALLOCATED( utau12_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        utau12_av(k,j,i) = utau12_av(k,j,i) + utau12(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'utau13' )
            IF ( ALLOCATED( utau13_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        utau13_av(k,j,i) = utau13_av(k,j,i) + utau13(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vtau12' )
            IF ( ALLOCATED( vtau12_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vtau12_av(k,j,i) = vtau12_av(k,j,i) + vtau12(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vtau22' )
            IF ( ALLOCATED( vtau22_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vtau22_av(k,j,i) = vtau22_av(k,j,i) + vtau22(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'vtau23' )
            IF ( ALLOCATED( vtau23_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        vtau23_av(k,j,i) = vtau23_av(k,j,i) + vtau23(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'wtau13' )
            IF ( ALLOCATED( wtau13_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        wtau13_av(k,j,i) = wtau13_av(k,j,i) + wtau13(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'wtau23' )
            IF ( ALLOCATED( wtau23_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        wtau23_av(k,j,i) = wtau23_av(k,j,i) + wtau23(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'wtau33' )
            IF ( ALLOCATED( wtau33_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        wtau33_av(k,j,i) = wtau33_av(k,j,i) + wtau33(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'pu_c' )
            IF ( ALLOCATED( pu_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        pu_c_av(k,j,i) = pu_c_av(k,j,i) + pu_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'pv_c' )
            IF ( ALLOCATED( pv_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        pv_c_av(k,j,i) = pv_c_av(k,j,i) + pv_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'pw_c' )
            IF ( ALLOCATED( pw_c_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        pw_c_av(k,j,i) = pw_c_av(k,j,i) + pw_c(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'buo' )
            IF ( ALLOCATED( buo_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        buo_av(k,j,i) = buo_av(k,j,i) + buo(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'tauijSij' )
            IF ( ALLOCATED( tauijSij_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        tauijSij_av(k,j,i) = tauijSij_av(k,j,i) + tauijSij(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'Ptw' )
            IF ( ALLOCATED( Ptw_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        Ptw_av(k,j,i) = Ptw_av(k,j,i) + Ptw(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF

          CASE ( 'Pwtm' )
            IF ( ALLOCATED( Pwtm_av ) )  THEN
               DO  i = nxlg, nxrg
                  DO  j = nysg, nyng
                     DO  k = nzb, nzt+1
                        Pwtm_av(k,j,i) = Pwtm_av(k,j,i) + Pwtm(k,j,i)
                     ENDDO
                  ENDDO
               ENDDO
            ENDIF
          ! EOC - maas

          ! BOC - Xu
          CASE ( 'wu_sgs' )
             IF ( ALLOCATED( wu_sgs_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wu_sgs_av(k,j,i) = wu_sgs_av(k,j,i) + wu_sgs(k,j,i)
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wv_sgs' )
             IF ( ALLOCATED( wv_sgs_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wv_sgs_av(k,j,i) = wv_sgs_av(k,j,i) + wv_sgs(k,j,i)
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wpt_sgs' )
             IF ( ALLOCATED( wpt_sgs_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wpt_sgs_av(k,j,i) = wpt_sgs_av(k,j,i) + wpt_sgs(k,j,i)
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF
          ! EOC - Xu

          CASE DEFAULT
             CONTINUE

       END SELECT

    ELSEIF ( mode == 'average' )  THEN

       SELECT CASE ( TRIM( variable ) )

!
!--       Uncomment and extend the following lines, if necessary.
!--       The arrays for storing the user defined quantities (here u2_av) have to be declared and
!--       defined by the user!
!--       Sample for user-defined output:
!          CASE ( 'u2' )
!             IF ( ALLOCATED( u2_av ) )  THEN
!                DO  i = nxlg, nxrg
!                   DO  j = nysg, nyng
!                      DO  k = nzb, nzt+1
!                         u2_av(k,j,i) = u2_av(k,j,i) / REAL( average_count_3d, KIND=wp )
!                      ENDDO
!                   ENDDO
!                ENDDO
!             ENDIF

          ! BOC - maas
          CASE ( 'u_c' )
             IF ( ALLOCATED( u_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         u_c_av(k,j,i) = u_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'v_c' )
             IF ( ALLOCATED( v_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         v_c_av(k,j,i) = v_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'w_c' )
             IF ( ALLOCATED( w_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         w_c_av(k,j,i) = w_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uu_c' )
             IF ( ALLOCATED( uu_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uu_c_av(k,j,i) = uu_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uv_c' )
             IF ( ALLOCATED( uv_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uv_c_av(k,j,i) = uv_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uw_c' )
             IF ( ALLOCATED( uw_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uw_c_av(k,j,i) = uw_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vv_c' )
             IF ( ALLOCATED( vv_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vv_c_av(k,j,i) = vv_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vw_c' )
             IF ( ALLOCATED( vw_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vw_c_av(k,j,i) = vw_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'ww_c' )
             IF ( ALLOCATED( ww_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         ww_c_av(k,j,i) = ww_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uuu_c' )
             IF ( ALLOCATED( uuu_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uuu_c_av(k,j,i) = uuu_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uuv_c' )
             IF ( ALLOCATED( uuv_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uuv_c_av(k,j,i) = uuv_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uuw_c' )
             IF ( ALLOCATED( uuw_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uuw_c_av(k,j,i) = uuw_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uvv_c' )
             IF ( ALLOCATED( uvv_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uvv_c_av(k,j,i) = uvv_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'uww_c' )
             IF ( ALLOCATED( uww_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         uww_c_av(k,j,i) = uww_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vvv_c' )
             IF ( ALLOCATED( vvv_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vvv_c_av(k,j,i) = vvv_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vvw_c' )
             IF ( ALLOCATED( vvw_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vvw_c_av(k,j,i) = vvw_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vww_c' )
             IF ( ALLOCATED( vww_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vww_c_av(k,j,i) = vww_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'www_c' )
             IF ( ALLOCATED( www_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         www_c_av(k,j,i) = www_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'utau11' )
             IF ( ALLOCATED( utau11_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         utau11_av(k,j,i) = utau11_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'utau12' )
             IF ( ALLOCATED( utau12_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         utau12_av(k,j,i) = utau12_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'utau13' )
             IF ( ALLOCATED( utau13_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         utau13_av(k,j,i) = utau13_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vtau12' )
             IF ( ALLOCATED( vtau12_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vtau12_av(k,j,i) = vtau12_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vtau22' )
             IF ( ALLOCATED( vtau22_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vtau22_av(k,j,i) = vtau22_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'vtau23' )
             IF ( ALLOCATED( vtau23_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         vtau23_av(k,j,i) = vtau23_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wtau13' )
             IF ( ALLOCATED( wtau13_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wtau13_av(k,j,i) = wtau13_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wtau23' )
             IF ( ALLOCATED( wtau23_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wtau23_av(k,j,i) = wtau23_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wtau33' )
             IF ( ALLOCATED( wtau33_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wtau33_av(k,j,i) = wtau33_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'pu_c' )
             IF ( ALLOCATED( pu_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         pu_c_av(k,j,i) = pu_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'pv_c' )
             IF ( ALLOCATED( pv_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         pv_c_av(k,j,i) = pv_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'pw_c' )
             IF ( ALLOCATED( pw_c_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         pw_c_av(k,j,i) = pw_c_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'buo' )
             IF ( ALLOCATED( buo_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         buo_av(k,j,i) = buo_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'tauijSij' )
             IF ( ALLOCATED( tauijSij_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         tauijSij_av(k,j,i) = tauijSij_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'Ptw' )
             IF ( ALLOCATED( Ptw_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         Ptw_av(k,j,i) = Ptw_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'Pwtm' )
             IF ( ALLOCATED( Pwtm_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         Pwtm_av(k,j,i) = Pwtm_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF
          ! EOC - maas

          ! BOC - Xu
          CASE ( 'wu_sgs' )
             IF ( ALLOCATED( wu_sgs_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wu_sgs_av(k,j,i) = wu_sgs_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wv_sgs' )
             IF ( ALLOCATED( wv_sgs_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wv_sgs_av(k,j,i) = wv_sgs_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF

          CASE ( 'wpt_sgs' )
             IF ( ALLOCATED( wpt_sgs_av ) )  THEN
                DO  i = nxlg, nxrg
                   DO  j = nysg, nyng
                      DO  k = nzb, nzt+1
                         wpt_sgs_av(k,j,i) = wpt_sgs_av(k,j,i) / REAL( average_count_3d, KIND=wp )
                      ENDDO
                   ENDDO
                ENDDO
             ENDIF
          ! EOC - Xu

       END SELECT

    ENDIF


 END SUBROUTINE user_3d_data_averaging


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Resorts the user-defined output quantity with indices (k,j,i) to a temporary array with indices
!> (i,j,k) and sets the grid on which it is defined. Allowed values for grid are "zu" and "zw".
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_data_output_2d( av, variable, found, grid, local_pf, two_d, nzb_do, nzt_do )


    CHARACTER(LEN=*) ::  grid      !<
    CHARACTER(LEN=*) ::  variable  !<

    INTEGER(iwp) ::  av      !< flag to control data output of instantaneous or time-averaged data
    INTEGER(iwp) ::  i       !< grid index along x-direction
    INTEGER(iwp) ::  j       !< grid index along y-direction
    INTEGER(iwp) ::  k       !< grid index along z-direction
!    INTEGER(iwp) ::  m       !< running index surface elements
    INTEGER(iwp) ::  nzb_do  !< lower limit of the domain (usually nzb)
    INTEGER(iwp) ::  nzt_do  !< upper limit of the domain (usually nzt+1)

    LOGICAL      ::  found  !<
    LOGICAL      ::  two_d  !< flag parameter that indicates 2D variables (horizontal cross sections)

    REAL(wp) ::  fill_value = -999.0_wp    !< value for the _FillValue attribute

    REAL(wp), DIMENSION(nxl:nxr,nys:nyn,nzb_do:nzt_do) ::  local_pf  !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
    IF ( av == 0  .OR.  local_pf(nxl,nys,nzb_do) == 0.0_wp  .OR.  two_d )  CONTINUE


    found = .TRUE.

    SELECT CASE ( TRIM( variable ) )

!
!--    Uncomment and extend the following lines, if necessary.
!--    The arrays for storing the user defined quantities (here u2 and u2_av) have to be declared
!--    and defined by the user!
!--    Sample for user-defined output:
!       CASE ( 'u2_xy', 'u2_xz', 'u2_yz' )
!          IF ( av == 0 )  THEN
!             DO  i = nxl, nxr
!                DO  j = nys, nyn
!                   DO  k = nzb_do, nzt_do
!                      local_pf(i,j,k) = u2(k,j,i)
!                   ENDDO
!                ENDDO
!             ENDDO
!          ELSE
!             IF ( .NOT. ALLOCATED( u2_av ) )  THEN
!                ALLOCATE( u2_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
!                u2_av = REAL( fill_value, KIND = wp )
!             ENDIF
!             DO  i = nxl, nxr
!                DO  j = nys, nyn
!                   DO  k = nzb_do, nzt_do
!                      local_pf(i,j,k) = u2_av(k,j,i)
!                   ENDDO
!                ENDDO
!             ENDDO
!          ENDIF
!
!          grid = 'zu'
!
!--    In case two-dimensional surface variables are output, the user has to access related
!--    surface-type. Uncomment and extend following lines appropriately (example output of vertical
!--    surface momentum flux of u-component). Please note, surface elements can be distributed over
!--    several data types, depending on their respective surface properties.
!       CASE ( 'usws_xy' )
!          IF ( av == 0 )  THEN
!
!--           Horizontal default-type surfaces
!             DO  m = 1, surf_def_h(0)%ns
!                i = surf_def_h(0)%i(m)
!                j = surf_def_h(0)%j(m)
!                local_pf(i,j,1) = surf_def_h(0)%usws(m)
!             ENDDO
!
!--           Horizontal natural-type surfaces
!             DO  m = 1, surf_lsm_h%ns
!                i = surf_lsm_h%i(m)
!                j = surf_lsm_h%j(m)
!                local_pf(i,j,1) = surf_lsm_h%usws(m)
!             ENDDO
!
!--           Horizontal urban-type surfaces
!             DO  m = 1, surf_usm_h%ns
!                i = surf_usm_h%i(m)
!                j = surf_usm_h%j(m)
!                local_pf(i,j,1) = surf_usm_h%usws(m)
!             ENDDO
!          ENDIF
!
!          grid = 'zu'
!--

       ! BOC - maas
       CASE ( 'u_c_xy', 'u_c_xz', 'u_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = u_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( u_c_av ) )  THEN
                ALLOCATE( u_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                u_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = u_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'v_c_xy', 'v_c_xz', 'v_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = v_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( v_c_av ) )  THEN
                ALLOCATE( v_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                v_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = v_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'w_c_xy', 'w_c_xz', 'w_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = w_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( w_c_av ) )  THEN
                ALLOCATE( w_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                w_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = w_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uu_c_xy', 'uu_c_xz', 'uu_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uu_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uu_c_av ) )  THEN
                ALLOCATE( uu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uu_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uu_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uv_c_xy', 'uv_c_xz', 'uv_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uv_c_av ) )  THEN
                ALLOCATE( uv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uw_c_xy', 'uw_c_xz', 'uw_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uw_c_av ) )  THEN
                ALLOCATE( uw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vv_c_xy', 'vv_c_xz', 'vv_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vv_c_av ) )  THEN
                ALLOCATE( vv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vw_c_xy', 'vw_c_xz', 'vw_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vw_c_av ) )  THEN
                ALLOCATE( vw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'ww_c_xy', 'ww_c_xz', 'ww_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = ww_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( ww_c_av ) )  THEN
                ALLOCATE( ww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                ww_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = ww_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uuu_c_xy', 'uuu_c_xz', 'uuu_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuu_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uuu_c_av ) )  THEN
                ALLOCATE( uuu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uuu_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuu_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uuv_c_xy', 'uuv_c_xz', 'uuv_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uuv_c_av ) )  THEN
                ALLOCATE( uuv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uuv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uuw_c_xy', 'uuw_c_xz', 'uuw_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uuw_c_av ) )  THEN
                ALLOCATE( uuw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uuw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uvv_c_xy', 'uvv_c_xz', 'uvv_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uvv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uvv_c_av ) )  THEN
                ALLOCATE( uvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uvv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uvv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'uww_c_xy', 'uww_c_xz', 'uww_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uww_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uww_c_av ) )  THEN
                ALLOCATE( uww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uww_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uww_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vvv_c_xy', 'vvv_c_xz', 'vvv_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vvv_c_av ) )  THEN
                ALLOCATE( vvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vvv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vvw_c_xy', 'vvw_c_xz', 'vvw_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vvw_c_av ) )  THEN
                ALLOCATE( vvw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vvw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vww_c_xy', 'vww_c_xz', 'vww_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vww_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vww_c_av ) )  THEN
                ALLOCATE( vww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vww_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vww_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'www_c_xy', 'www_c_xz', 'www_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = www_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( www_c_av ) )  THEN
                ALLOCATE( www_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                www_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = www_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'utau11_xy', 'utau11_xz', 'utau11_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau11(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( utau11_av ) )  THEN
                ALLOCATE( utau11_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                utau11_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau11_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'utau12_xy', 'utau12_xz', 'utau12_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau12(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( utau12_av ) )  THEN
                ALLOCATE( utau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                utau12_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau12_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'utau13_xy', 'utau13_xz', 'utau13_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau13(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( utau13_av ) )  THEN
                ALLOCATE( utau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                utau13_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau13_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vtau12_xy', 'vtau12_xz', 'vtau12_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau12(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vtau12_av ) )  THEN
                ALLOCATE( vtau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vtau12_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau12_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vtau22_xy', 'vtau22_xz', 'vtau22_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau22(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vtau22_av ) )  THEN
                ALLOCATE( vtau22_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vtau22_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau22_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'vtau23_xy', 'vtau23_xz', 'vtau23_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau23(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vtau23_av ) )  THEN
                ALLOCATE( vtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vtau23_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau23_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'wtau13_xy', 'wtau13_xz', 'wtau13_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau13(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wtau13_av ) )  THEN
                ALLOCATE( wtau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wtau13_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau13_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'wtau23_xy', 'wtau23_xz', 'wtau23_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau23(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wtau23_av ) )  THEN
                ALLOCATE( wtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wtau23_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau23_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'wtau33_xy', 'wtau33_xz', 'wtau33_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau33(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wtau33_av ) )  THEN
                ALLOCATE( wtau33_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wtau33_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau33_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'pu_c_xy', 'pu_c_xz', 'pu_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pu_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( pu_c_av ) )  THEN
                ALLOCATE( pu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                pu_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pu_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'pv_c_xy', 'pv_c_xz', 'pv_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( pv_c_av ) )  THEN
                ALLOCATE( pv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                pv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'pw_c_xy', 'pw_c_xz', 'pw_c_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( pw_c_av ) )  THEN
                ALLOCATE( pw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                pw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'buo_xy', 'buo_xz', 'buo_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = buo(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( buo_av ) )  THEN
                ALLOCATE( buo_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                buo_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = buo_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'tauijSij_xy', 'tauijSij_xz', 'tauijSij_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = tauijSij(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( tauijSij_av ) )  THEN
                ALLOCATE( tauijSij_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                tauijSij_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = tauijSij_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'Ptw_xy', 'Ptw_xz', 'Ptw_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Ptw(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( Ptw_av ) )  THEN
                ALLOCATE( Ptw_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                Ptw_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Ptw_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zu'

       CASE ( 'Pwtm_xy', 'Pwtm_xz', 'Pwtm_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Pwtm(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( Pwtm_av ) )  THEN
                ALLOCATE( Pwtm_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                Pwtm_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Pwtm_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF
          
          grid = 'zu'
       ! EOC - maas

       ! BOC - Xu
       CASE ( 'wu_sgs_xy', 'wu_sgs_xz', 'wu_sgs_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wu_sgs(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wu_sgs_av ) )  THEN
                ALLOCATE( wu_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wu_sgs_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wu_sgs_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zw'

       CASE ( 'wv_sgs_xy', 'wv_sgs_xz', 'wv_sgs_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wv_sgs(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wv_sgs_av ) )  THEN
                ALLOCATE( wv_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wv_sgs_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wv_sgs_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zw'

       CASE ( 'wpt_sgs_xy', 'wpt_sgs_xz', 'wpt_sgs_yz' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wpt_sgs(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wpt_sgs_av ) )  THEN
                ALLOCATE( wpt_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wpt_sgs_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wpt_sgs_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

          grid = 'zw'
       ! EOC - Xu

       CASE DEFAULT
          found = .FALSE.
          grid  = 'none'

    END SELECT


 END SUBROUTINE user_data_output_2d


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Resorts the user-defined output quantity with indices (k,j,i) to a temporary array with indices
!> (i,j,k).
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_data_output_3d( av, variable, found, local_pf, nzb_do, nzt_do )


    CHARACTER(LEN=*) ::  variable  !<

    INTEGER(iwp) ::  av     !<
    INTEGER(iwp) ::  i      !<
    INTEGER(iwp) ::  j      !<
    INTEGER(iwp) ::  k      !<
    INTEGER(iwp) ::  nzb_do !< lower limit of the data output (usually 0)
    INTEGER(iwp) ::  nzt_do !< vertical upper limit of the data output (usually nz_do3d)

    LOGICAL      ::  found  !<

    REAL(wp) ::  fill_value = -999.0_wp  !< value for the _FillValue attribute

    REAL(wp), DIMENSION(nxl:nxr,nys:nyn,nzb_do:nzt_do) ::  local_pf  !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
    IF ( av == 0  .OR.  local_pf(nxl,nys,nzb_do) == 0.0_wp )  CONTINUE


    found = .TRUE.

    SELECT CASE ( TRIM( variable ) )

!
!--    Uncomment and extend the following lines, if necessary.
!--    The arrays for storing the user defined quantities (here u2 and u2_av) have to be declared
!--    and defined by the user!
!--    Sample for user-defined output:
!       CASE ( 'u2' )
!          IF ( av == 0 )  THEN
!             DO  i = nxl, nxr
!                DO  j = nys, nyn
!                   DO  k = nzb_do, nzt_do
!                      local_pf(i,j,k) = u2(k,j,i)
!                   ENDDO
!                ENDDO
!             ENDDO
!          ELSE
!             IF ( .NOT. ALLOCATED( u2_av ) )  THEN
!                ALLOCATE( u2_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
!                u2_av = REAL( fill_value, KIND = wp )
!             ENDIF
!             DO  i = nxl, nxr
!                DO  j = nys, nyn
!                   DO  k = nzb_do, nzt_do
!                      local_pf(i,j,k) = u2_av(k,j,i)
!                   ENDDO
!                ENDDO
!             ENDDO
!          ENDIF
!

       ! BOC - maas
       CASE ( 'u_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = u_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( u_c_av ) )  THEN
                ALLOCATE( u_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                u_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = u_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'v_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = v_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( v_c_av ) )  THEN
                ALLOCATE( v_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                v_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = v_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'w_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = w_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( w_c_av ) )  THEN
                ALLOCATE( w_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                w_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = w_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uu_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uu_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uu_c_av ) )  THEN
                ALLOCATE( uu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uu_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uu_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uv_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uv_c_av ) )  THEN
                ALLOCATE( uv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uw_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uw_c_av ) )  THEN
                ALLOCATE( uw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vv_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vv_c_av ) )  THEN
                ALLOCATE( vv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vw_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vw_c_av ) )  THEN
                ALLOCATE( vw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'ww_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = ww_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( ww_c_av ) )  THEN
                ALLOCATE( ww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                ww_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = ww_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uuu_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuu_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uuu_c_av ) )  THEN
                ALLOCATE( uuu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uuu_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuu_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uuv_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uuv_c_av ) )  THEN
                ALLOCATE( uuv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uuv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uuw_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uuw_c_av ) )  THEN
                ALLOCATE( uuw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uuw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uuw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uvv_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uvv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uvv_c_av ) )  THEN
                ALLOCATE( uvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uvv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uvv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'uww_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uww_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( uww_c_av ) )  THEN
                ALLOCATE( uww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                uww_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = uww_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vvv_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vvv_c_av ) )  THEN
                ALLOCATE( vvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vvv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vvw_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vvw_c_av ) )  THEN
                ALLOCATE( vvw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vvw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vvw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vww_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vww_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vww_c_av ) )  THEN
                ALLOCATE( vww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vww_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vww_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'www_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = www_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( www_c_av ) )  THEN
                ALLOCATE( www_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                www_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = www_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'utau11' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau11(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( utau11_av ) )  THEN
                ALLOCATE( utau11_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                utau11_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau11_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'utau12' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau12(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( utau12_av ) )  THEN
                ALLOCATE( utau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                utau12_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau12_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'utau13' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau13(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( utau13_av ) )  THEN
                ALLOCATE( utau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                utau13_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = utau13_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vtau12' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau12(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vtau12_av ) )  THEN
                ALLOCATE( vtau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vtau12_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau12_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vtau22' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau22(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vtau22_av ) )  THEN
                ALLOCATE( vtau22_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vtau22_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau22_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'vtau23' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau23(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( vtau23_av ) )  THEN
                ALLOCATE( vtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                vtau23_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = vtau23_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'wtau13' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau13(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wtau13_av ) )  THEN
                ALLOCATE( wtau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wtau13_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau13_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'wtau23' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau23(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wtau23_av ) )  THEN
                ALLOCATE( wtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wtau23_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau23_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'wtau33' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau33(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wtau33_av ) )  THEN
                ALLOCATE( wtau33_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wtau33_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wtau33_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'pu_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pu_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( pu_c_av ) )  THEN
                ALLOCATE( pu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                pu_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pu_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'pv_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pv_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( pv_c_av ) )  THEN
                ALLOCATE( pv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                pv_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pv_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'pw_c' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pw_c(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( pw_c_av ) )  THEN
                ALLOCATE( pw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                pw_c_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = pw_c_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'buo' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = buo(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( buo_av ) )  THEN
                ALLOCATE( buo_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                buo_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = buo_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'tauijSij' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = tauijSij(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( tauijSij_av ) )  THEN
                ALLOCATE( tauijSij_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                tauijSij_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = tauijSij_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'Ptw' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Ptw(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( Ptw_av ) )  THEN
                ALLOCATE( Ptw_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                Ptw_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Ptw_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'Pwtm' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Pwtm(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( Pwtm_av ) )  THEN
                ALLOCATE( Pwtm_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                Pwtm_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = Pwtm_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF
       ! EOC - maas

       ! BOC - Xu
       CASE ( 'wu_sgs' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wu_sgs(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wu_sgs_av ) )  THEN
                ALLOCATE( wu_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wu_sgs_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wu_sgs_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'wv_sgs' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wv_sgs(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wv_sgs_av ) )  THEN
                ALLOCATE( wv_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wv_sgs_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wv_sgs_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF

       CASE ( 'wpt_sgs' )
          IF ( av == 0 )  THEN
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wpt_sgs(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ELSE
             IF ( .NOT. ALLOCATED( wpt_sgs_av ) )  THEN
                ALLOCATE( wpt_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
                wpt_sgs_av = REAL( fill_value, KIND = wp )
             ENDIF
             DO  i = nxl, nxr
                DO  j = nys, nyn
                   DO  k = nzb_do, nzt_do
                      local_pf(i,j,k) = wpt_sgs_av(k,j,i)
                   ENDDO
                ENDDO
             ENDDO
          ENDIF
       ! EOC - Xu

       CASE DEFAULT
          found = .FALSE.

    END SELECT


 END SUBROUTINE user_data_output_3d


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Calculation of user-defined statistics, i.e. horizontally averaged profiles and time series.
!> This routine is called for every statistic region sr defined by the user, but at least for the
!> region "total domain" (sr=0). See section 3.5.4 on how to define, calculate, and output user
!> defined quantities.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_statistics( mode, sr, tn )


    CHARACTER(LEN=*) ::  mode  !<
    INTEGER(iwp) ::  i   !<
    INTEGER(iwp) ::  j   !<
    INTEGER(iwp) ::  k   !<
    INTEGER(iwp) ::  sr  !<
    INTEGER(iwp) ::  tn  !<

!    REAL(wp), DIMENSION(:), ALLOCATABLE ::  ts_value_l  !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
    IF ( sr == 0  .OR.  tn == 0 )  CONTINUE

    IF ( mode == 'profiles' )  THEN

!
!--    Sample on how to calculate horizontally averaged profiles of user-defined quantities. Each
!--    quantity is identified by the index "pr_palm+#" where "#" is an integer starting from 1.
!--    These user-profile-numbers must also be assigned to the respective strings given by
!--    data_output_pr_user in routine user_check_data_output_pr.

!       !$OMP DO
!       DO  i = nxl, nxr
!          DO  j = nys, nyn
!             DO  k = nzb+1, nzt
!!
!!--             Sample on how to calculate the profile of the resolved-scale horizontal momentum
!!--             flux u*v*
!                sums_l(k,pr_palm+1,tn) = sums_l(k,pr_palm+1,tn) +                                  &
!                                         ( 0.5_wp * ( u(k,j,i) + u(k,j,i+1) ) - hom(k,1,1,sr) ) *  &
!                                         ( 0.5_wp * ( v(k,j,i) + v(k,j+1,i) ) - hom(k,1,2,sr) ) *  &
!                                         rmask(j,i,sr) * MERGE( 1.0_wp, 0.0_wp,                    &
!                                         BTEST( topo_flags(k,j,i), 0 ) )
!!
!!--             Further profiles can be defined and calculated by increasing the second index of
!!--             array sums_l (replace ... appropriately)
!                sums_l(k,pr_palm+2,tn) = sums_l(k,pr_palm+2,tn) + ...   * rmask(j,i,sr)
!             ENDDO
!          ENDDO
!       ENDDO

    ELSEIF ( mode == 'time_series' )  THEN


!       ALLOCATE ( ts_value_l(dots_num_user) )
!
!--    Sample on how to add values for the user-defined time series quantities.
!--    These have to be defined before in routine user_init. This sample creates two time series for
!--    the absolut values of the horizontal velocities u and v.
!       ts_value_l = 0.0_wp
!       ts_value_l(1) = ABS( u_max )
!       ts_value_l(2) = ABS( v_max )
!
!--     Collect / send values to PE0, because only PE0 outputs the time series.
!--     CAUTION: Collection is done by taking the sum over all processors. You may have to normalize
!--              this sum, depending on the quantity that you like to calculate. For serial runs,
!--              nothing has to be done.
!--     HINT: If the time series value that you are calculating has the same value on all PEs, you
!--           can omit the MPI_ALLREDUCE call and assign ts_value(dots_num_palm+1:,sr) = ts_value_l directly.
!#if defined( __parallel )
!       IF ( collective_wait )  CALL MPI_BARRIER( comm2d, ierr )
!       CALL MPI_ALLREDUCE( ts_value_l(1), ts_value(dots_num_palm+1,sr), dots_num_user, MPI_REAL,   &
!                           MPI_MAX, comm2d, ierr )
!#else
!       ts_value(dots_num_palm+1:dots_num_palm+dots_num_user,sr) = ts_value_l
!#endif

    ENDIF

 END SUBROUTINE user_statistics


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Read module-specific global restart data (Fortran binary format).
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_rrd_global_ftn( found )


    LOGICAL, INTENT(OUT)  ::  found  !<


    found = .TRUE.


    SELECT CASE ( restart_string(1:length) )

       CASE ( 'global_paramter' )
!          READ ( 13 )  global_parameter

       CASE DEFAULT

          found = .FALSE.

    END SELECT


 END SUBROUTINE user_rrd_global_ftn


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Read module-specific global restart data (MPI-IO).
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_rrd_global_mpi

!    USE restart_data_mpi_io_mod,                                                                   &
!        ONLY:  rrd_mpi_io

!    CALL rrd_mpi_io( 'global_parameter', global_parameter )
    CONTINUE

 END SUBROUTINE user_rrd_global_mpi


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Read module-specific local restart data arrays (Fortran binary format).
!> Subdomain
!> index limits on file are given by nxl_on_file, etc. Indices nxlc, etc. indicate the range of
!> gridpoints to be mapped from the subdomain on file (f) to the subdomain of the current PE (c).
!> They have been calculated in routine rrd_local.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_rrd_local_ftn( k, nxlf, nxlc, nxl_on_file, nxrf, nxrc, nxr_on_file, nynf, nync,   &
                                nyn_on_file, nysf, nysc, nys_on_file, tmp_3d, found )


    INTEGER(iwp) ::  idum            !<
    INTEGER(iwp) ::  k               !<
    INTEGER(iwp) ::  nxlc            !<
    INTEGER(iwp) ::  nxlf            !<
    INTEGER(iwp) ::  nxl_on_file     !<
    INTEGER(iwp) ::  nxrc            !<
    INTEGER(iwp) ::  nxrf            !<
    INTEGER(iwp) ::  nxr_on_file     !<
    INTEGER(iwp) ::  nync            !<
    INTEGER(iwp) ::  nynf            !<
    INTEGER(iwp) ::  nyn_on_file     !<
    INTEGER(iwp) ::  nysc            !<
    INTEGER(iwp) ::  nysf            !<
    INTEGER(iwp) ::  nys_on_file     !<

    LOGICAL, INTENT(OUT)  ::  found  !<

    REAL(wp), DIMENSION(nzb:nzt+1,nys_on_file-nbgp:nyn_on_file+nbgp,nxl_on_file-nbgp:nxr_on_file+nbgp) :: tmp_3d  !<

!
!-- Next line is to avoid compiler warning about unused variables. Please remove.
!    idum = k + nxlc + nxlf + nxrc + nxrf + nync + nynf + nysc + nysf +                             &
!           INT( tmp_3d(nzb,nys_on_file,nxl_on_file) )

!
!-- Here the reading of user-defined restart data follows:
!-- Sample for user-defined output

    found = .TRUE.

    SELECT CASE ( restart_string(1:length) )

       CASE ( 'u2_av' )
!          IF ( .NOT. ALLOCATED( u2_av ) )  THEN
!               ALLOCATE( u2_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
!          ENDIF
!          IF ( k == 1 )  READ ( 13 )  tmp_3d
!             u2_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
!             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
!

       ! BOC - maas
       CASE ( 'u_c_av' )
         IF ( .NOT. ALLOCATED( u_c_av ) )  THEN
              ALLOCATE( u_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            u_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'v_c_av' )
         IF ( .NOT. ALLOCATED( v_c_av ) )  THEN
              ALLOCATE( v_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            v_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'w_c_av' )
         IF ( .NOT. ALLOCATED( w_c_av ) )  THEN
              ALLOCATE( w_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            w_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uu_c_av' )
         IF ( .NOT. ALLOCATED( uu_c_av ) )  THEN
              ALLOCATE( uu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uu_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uv_c_av' )
         IF ( .NOT. ALLOCATED( uv_c_av ) )  THEN
              ALLOCATE( uv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uv_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uw_c_av' )
         IF ( .NOT. ALLOCATED( uw_c_av ) )  THEN
              ALLOCATE( uw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uw_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vv_c_av' )
         IF ( .NOT. ALLOCATED( vv_c_av ) )  THEN
              ALLOCATE( vv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vv_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vw_c_av' )
         IF ( .NOT. ALLOCATED( vw_c_av ) )  THEN
              ALLOCATE( vw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vw_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'ww_c_av' )
         IF ( .NOT. ALLOCATED( ww_c_av ) )  THEN
              ALLOCATE( ww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            ww_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uuu_c_av' )
         IF ( .NOT. ALLOCATED( uuu_c_av ) )  THEN
              ALLOCATE( uuu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uuu_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uuv_c_av' )
         IF ( .NOT. ALLOCATED( uuv_c_av ) )  THEN
              ALLOCATE( uuv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uuv_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uuw_c_av' )
         IF ( .NOT. ALLOCATED( uuw_c_av ) )  THEN
              ALLOCATE( uuw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uuw_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uvv_c_av' )
         IF ( .NOT. ALLOCATED( uvv_c_av ) )  THEN
              ALLOCATE( uvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uvv_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'uww_c_av' )
         IF ( .NOT. ALLOCATED( uww_c_av ) )  THEN
              ALLOCATE( uww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            uww_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vvv_c_av' )
         IF ( .NOT. ALLOCATED( vvv_c_av ) )  THEN
              ALLOCATE( vvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vvv_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vvw_c_av' )
         IF ( .NOT. ALLOCATED( vvw_c_av ) )  THEN
              ALLOCATE( vvw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vvw_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vww_c_av' )
         IF ( .NOT. ALLOCATED( vww_c_av ) )  THEN
              ALLOCATE( vww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vww_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'www_c_av' )
         IF ( .NOT. ALLOCATED( www_c_av ) )  THEN
              ALLOCATE( www_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            www_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                  &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'utau11_av' )
         IF ( .NOT. ALLOCATED( utau11_av ) )  THEN
              ALLOCATE( utau11_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            utau11_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'utau12_av' )
         IF ( .NOT. ALLOCATED( utau12_av ) )  THEN
              ALLOCATE( utau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            utau12_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'utau13_av' )
         IF ( .NOT. ALLOCATED( utau13_av ) )  THEN
              ALLOCATE( utau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            utau13_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vtau12_av' )
         IF ( .NOT. ALLOCATED( vtau12_av ) )  THEN
              ALLOCATE( vtau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vtau12_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vtau22_av' )
         IF ( .NOT. ALLOCATED( vtau22_av ) )  THEN
              ALLOCATE( vtau22_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vtau22_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'vtau23_av' )
         IF ( .NOT. ALLOCATED( vtau23_av ) )  THEN
              ALLOCATE( vtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            vtau23_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'wtau13_av' )
         IF ( .NOT. ALLOCATED( wtau13_av ) )  THEN
              ALLOCATE( wtau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            wtau13_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'wtau23_av' )
         IF ( .NOT. ALLOCATED( wtau23_av ) )  THEN
              ALLOCATE( wtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            wtau23_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'wtau33_av' )
         IF ( .NOT. ALLOCATED( wtau33_av ) )  THEN
              ALLOCATE( wtau33_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            wtau33_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'pu_c_av' )
         IF ( .NOT. ALLOCATED( pu_c_av ) )  THEN
              ALLOCATE( pu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            pu_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'pv_c_av' )
         IF ( .NOT. ALLOCATED( pv_c_av ) )  THEN
              ALLOCATE( pv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            pv_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'pw_c_av' )
         IF ( .NOT. ALLOCATED( pw_c_av ) )  THEN
              ALLOCATE( pw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            pw_c_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'buo_av' )
         IF ( .NOT. ALLOCATED( buo_av ) )  THEN
              ALLOCATE( buo_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            buo_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'tauijSij_av' )
         IF ( .NOT. ALLOCATED( tauijSij_av ) )  THEN
              ALLOCATE( tauijSij_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            tauijSij_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                               &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       CASE ( 'Ptw_av' )
         IF ( .NOT. ALLOCATED( Ptw_av ) )  THEN
              ALLOCATE( Ptw_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            Ptw_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp) 
       CASE ( 'Pwtm_av' )
         IF ( .NOT. ALLOCATED( Pwtm_av ) )  THEN
              ALLOCATE( Pwtm_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
         ENDIF
         IF ( k == 1 )  READ ( 13 )  tmp_3d
            Pwtm_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                    &
            tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       ! EOC - maas

       ! BOC - Xu
       CASE ( 'wu_sgs' )
          IF ( .NOT. ALLOCATED( wu_sgs ) )  THEN
               ALLOCATE( wu_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
          ENDIF
          IF ( k == 1 )  READ ( 13 )  tmp_3d
             wu_sgs(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)

       CASE ( 'wu_sgs_av' )
          IF ( .NOT. ALLOCATED( wu_sgs_av ) )  THEN
               ALLOCATE( wu_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
          ENDIF
          IF ( k == 1 )  READ ( 13 )  tmp_3d
             wu_sgs_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                &
             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)

       CASE ( 'wv_sgs' )
          IF ( .NOT. ALLOCATED( wv_sgs ) )  THEN
               ALLOCATE( wv_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
          ENDIF
          IF ( k == 1 )  READ ( 13 )  tmp_3d
             wv_sgs(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                   &
             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)

       CASE ( 'wv_sgs_av' )
          IF ( .NOT. ALLOCATED( wv_sgs_av ) )  THEN
               ALLOCATE( wv_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
          ENDIF
          IF ( k == 1 )  READ ( 13 )  tmp_3d
             wv_sgs_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                &
             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)

       CASE ( 'wpt_sgs' )
          IF ( .NOT. ALLOCATED( wpt_sgs ) )  THEN
               ALLOCATE( wpt_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
          ENDIF
          IF ( k == 1 )  READ ( 13 )  tmp_3d
             wpt_sgs(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                                 &
             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)

       CASE ( 'wpt_sgs_av' )
          IF ( .NOT. ALLOCATED( wpt_sgs_av ) )  THEN
               ALLOCATE( wpt_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
          ENDIF
          IF ( k == 1 )  READ ( 13 )  tmp_3d
             wpt_sgs_av(:,nysc-nbgp:nync+nbgp,nxlc-nbgp:nxrc+nbgp) =                              &
             tmp_3d(:,nysf-nbgp:nynf+nbgp,nxlf-nbgp:nxrf+nbgp)
       ! EOC - Xu

       CASE DEFAULT

          found = .FALSE.

    END SELECT

 END SUBROUTINE user_rrd_local_ftn


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Read module-specific local restart data arrays (MPI-IO).
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_rrd_local_mpi

    USE restart_data_mpi_io_mod,                                                                   &
        ONLY:  rd_mpi_io_check_array, rrd_mpi_io

    IMPLICIT NONE

    LOGICAL ::  array_found

!    CALL rd_mpi_io_check_array( 'u2_av' , found = array_found )
!    IF ( array_found )  THEN
!       IF ( .NOT. ALLOCATED( u2_av ) )  ALLOCATE( u2_av(nysg:nyng,nxlg:nxrg) )
!       CALL rrd_mpi_io( 'rad_u2_av', rad_u2_av )
!    ENDIF

    ! BOC - maas
    CALL rd_mpi_io_check_array( 'u_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( u_c_av ) )  ALLOCATE( u_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'u_c_av', u_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'v_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( v_c_av ) )  ALLOCATE( v_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'v_c_av', v_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'w_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( w_c_av ) )  ALLOCATE( w_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'w_c_av', w_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uu_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uu_c_av ) )  ALLOCATE( uu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uu_c_av', uu_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uv_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uv_c_av ) )  ALLOCATE( uv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uv_c_av', uv_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uw_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uw_c_av ) )  ALLOCATE( uw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uw_c_av', uw_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vv_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vv_c_av ) )  ALLOCATE( vv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vv_c_av', vv_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vw_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vw_c_av ) )  ALLOCATE( vw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vw_c_av', vw_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'ww_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( ww_c_av ) )  ALLOCATE( ww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'ww_c_av', ww_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uuu_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uuu_c_av ) )  ALLOCATE( uuu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uuu_c_av', uuu_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uuv_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uuv_c_av ) )  ALLOCATE( uuv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uuv_c_av', uuv_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uuw_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uuw_c_av ) )  ALLOCATE( uuw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uuw_c_av', uuw_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uvv_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uvv_c_av ) )  ALLOCATE( uvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uvv_c_av', uvv_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'uww_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( uww_c_av ) )  ALLOCATE( uww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'uww_c_av', uww_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vvv_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vvv_c_av ) )  ALLOCATE( vvv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vvv_c_av', vvv_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vvw_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vvw_c_av ) )  ALLOCATE( vvw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vvw_c_av', vvw_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vww_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vww_c_av ) )  ALLOCATE( vww_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vww_c_av', vww_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'www_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( www_c_av ) )  ALLOCATE( www_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'www_c_av', www_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'utau11_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( utau11_av ) )  ALLOCATE( utau11_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'utau11_av', utau11_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'utau12_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( utau12_av ) )  ALLOCATE( utau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'utau12_av', utau12_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'utau13_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( utau13_av ) )  ALLOCATE( utau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'utau13_av', utau13_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vtau12_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vtau12_av ) )  ALLOCATE( vtau12_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vtau12_av', vtau12_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vtau22_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vtau22_av ) )  ALLOCATE( vtau22_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vtau22_av', vtau22_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'vtau23_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( vtau23_av ) )  ALLOCATE( vtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'vtau23_av', vtau23_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'wtau13_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wtau13_av ) )  ALLOCATE( wtau13_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wtau13_av', wtau13_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'wtau23_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wtau23_av ) )  ALLOCATE( wtau23_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wtau23_av', wtau23_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'wtau33_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wtau33_av ) )  ALLOCATE( wtau33_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wtau33_av', wtau33_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'pu_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( pu_c_av ) )  ALLOCATE( pu_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'pu_c_av', pu_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'pv_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( pv_c_av ) )  ALLOCATE( pv_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'pv_c_av', pv_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'pw_c_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( pw_c_av ) )  ALLOCATE( pw_c_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'pw_c_av', pw_c_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'buo_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( buo_av ) )  ALLOCATE( buo_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'buo_av', buo_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'tauijSij_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( tauijSij_av ) )  ALLOCATE( tauijSij_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'tauijSij_av', tauijSij_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'Ptw_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( Ptw_av ) )  ALLOCATE( Ptw_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'Ptw_av', Ptw_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'Pwtm_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( Pwtm_av ) )  ALLOCATE( Pwtm_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'Pwtm_av', Pwtm_av )
    ENDIF
    ! EOC - maas

    ! BOC - Xu
    CALL rd_mpi_io_check_array( 'wu_sgs' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wu_sgs ) )  ALLOCATE( wu_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wu_sgs', wu_sgs )
    ENDIF

    CALL rd_mpi_io_check_array( 'wu_sgs_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wu_sgs_av ) )  ALLOCATE( wu_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wu_sgs_av', wu_sgs_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'wv_sgs' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wv_sgs ) )  ALLOCATE( wv_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wv_sgs', wv_sgs )
    ENDIF

    CALL rd_mpi_io_check_array( 'wv_sgs_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wv_sgs_av ) )  ALLOCATE( wv_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wv_sgs_av', wv_sgs_av )
    ENDIF

    CALL rd_mpi_io_check_array( 'wpt_sgs' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wpt_sgs ) )  ALLOCATE( wpt_sgs(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wpt_sgs', wpt_sgs )
    ENDIF

    CALL rd_mpi_io_check_array( 'wpt_sgs_av' , found = array_found )
    IF ( array_found )  THEN
       IF ( .NOT. ALLOCATED( wpt_sgs_av ) )  ALLOCATE( wpt_sgs_av(nzb:nzt+1,nysg:nyng,nxlg:nxrg) )
       CALL rrd_mpi_io( 'wpt_sgs_av', wpt_sgs_av )
    ENDIF
    ! EOC - Xu

    CONTINUE

 END SUBROUTINE user_rrd_local_mpi


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Writes global and user-defined restart data into binary file(s) for restart runs.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_wrd_global

!    USE restart_data_mpi_io_mod,                                                                   &
!        ONLY:  wrd_mpi_io

    IF ( TRIM( restart_data_format_output ) == 'fortran_binary' )  THEN

!       CALL wrd_write_string( 'global_parameter' )
!       WRITE ( 14 )  global_parameter

    ELSEIF ( restart_data_format_output(1:3) == 'mpi' )  THEN

!    CALL rrd_mpi_io( 'global_parameter', global_parameter )

    ENDIF

 END SUBROUTINE user_wrd_global


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Writes processor specific and user-defined restart data into binary file(s) for restart runs.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_wrd_local

    USE restart_data_mpi_io_mod,                                                                   &
        ONLY:  wrd_mpi_io

!
!-- Here the user-defined actions at the end of a job follow.
!-- Sample for user-defined output:

    ! BOC - Xu
    IF ( TRIM( restart_data_format_output ) == 'fortran_binary' )  THEN

        ! BOC - maas
        IF ( ALLOCATED( u_c_av ) )  THEN
            CALL wrd_write_string( 'u_c_av' )
            WRITE ( 14 )  u_c_av
        ENDIF
        IF ( ALLOCATED( v_c_av ) )  THEN
            CALL wrd_write_string( 'v_c_av' )
            WRITE ( 14 )  v_c_av
        ENDIF
        IF ( ALLOCATED( w_c_av ) )  THEN
            CALL wrd_write_string( 'w_c_av' )
            WRITE ( 14 )  w_c_av
        ENDIF
        IF ( ALLOCATED( uu_c_av ) )  THEN
            CALL wrd_write_string( 'uu_c_av' )
            WRITE ( 14 )  uu_c_av
        ENDIF
        IF ( ALLOCATED( uv_c_av ) )  THEN
            CALL wrd_write_string( 'uv_c_av' )
            WRITE ( 14 )  uv_c_av
        ENDIF
        IF ( ALLOCATED( uw_c_av ) )  THEN
            CALL wrd_write_string( 'uw_c_av' )
            WRITE ( 14 )  uw_c_av
        ENDIF
        IF ( ALLOCATED( vv_c_av ) )  THEN
            CALL wrd_write_string( 'vv_c_av' )
            WRITE ( 14 )  vv_c_av
        ENDIF
        IF ( ALLOCATED( vw_c_av ) )  THEN
            CALL wrd_write_string( 'vw_c_av' )
            WRITE ( 14 )  vw_c_av
        ENDIF
        IF ( ALLOCATED( ww_c_av ) )  THEN
            CALL wrd_write_string( 'ww_c_av' )
            WRITE ( 14 )  ww_c_av
        ENDIF
        IF ( ALLOCATED( uuu_c_av ) )  THEN
            CALL wrd_write_string( 'uuu_c_av' )
            WRITE ( 14 )  uuu_c_av
        ENDIF
        IF ( ALLOCATED( uuv_c_av ) )  THEN
            CALL wrd_write_string( 'uuv_c_av' )
            WRITE ( 14 )  uuv_c_av
        ENDIF
        IF ( ALLOCATED( uuw_c_av ) )  THEN
            CALL wrd_write_string( 'uuw_c_av' )
            WRITE ( 14 )  uuw_c_av
        ENDIF
        IF ( ALLOCATED( uvv_c_av ) )  THEN
            CALL wrd_write_string( 'uvv_c_av' )
            WRITE ( 14 )  uvv_c_av
        ENDIF
        IF ( ALLOCATED( uww_c_av ) )  THEN
            CALL wrd_write_string( 'uww_c_av' )
            WRITE ( 14 )  uww_c_av
        ENDIF
        IF ( ALLOCATED( vvv_c_av ) )  THEN
            CALL wrd_write_string( 'vvv_c_av' )
            WRITE ( 14 )  vvv_c_av
        ENDIF
        IF ( ALLOCATED( vvw_c_av ) )  THEN
            CALL wrd_write_string( 'vvw_c_av' )
            WRITE ( 14 )  vvw_c_av
        ENDIF
        IF ( ALLOCATED( vww_c_av ) )  THEN
            CALL wrd_write_string( 'vww_c_av' )
            WRITE ( 14 )  vww_c_av
        ENDIF
        IF ( ALLOCATED( www_c_av ) )  THEN
            CALL wrd_write_string( 'www_c_av' )
            WRITE ( 14 )  www_c_av
        ENDIF
        IF ( ALLOCATED( utau11_av ) )  THEN
            CALL wrd_write_string( 'utau11_av' )
            WRITE ( 14 )  utau11_av
        ENDIF
        IF ( ALLOCATED( utau12_av ) )  THEN
            CALL wrd_write_string( 'utau12_av' )
            WRITE ( 14 )  utau12_av
        ENDIF
        IF ( ALLOCATED( utau13_av ) )  THEN
            CALL wrd_write_string( 'utau13_av' )
            WRITE ( 14 )  utau13_av
        ENDIF
        IF ( ALLOCATED( vtau12_av ) )  THEN
            CALL wrd_write_string( 'vtau12_av' )
            WRITE ( 14 )  vtau12_av
        ENDIF
        IF ( ALLOCATED( vtau22_av ) )  THEN
            CALL wrd_write_string( 'vtau22_av' )
            WRITE ( 14 )  vtau22_av
        ENDIF
        IF ( ALLOCATED( vtau23_av ) )  THEN
            CALL wrd_write_string( 'vtau23_av' )
            WRITE ( 14 )  vtau23_av
        ENDIF
        IF ( ALLOCATED( wtau13_av ) )  THEN
            CALL wrd_write_string( 'wtau13_av' )
            WRITE ( 14 )  wtau13_av
        ENDIF
        IF ( ALLOCATED( wtau23_av ) )  THEN
            CALL wrd_write_string( 'wtau23_av' )
            WRITE ( 14 )  wtau23_av
        ENDIF
        IF ( ALLOCATED( wtau33_av ) )  THEN
            CALL wrd_write_string( 'wtau33_av' )
            WRITE ( 14 )  wtau33_av
        ENDIF
        IF ( ALLOCATED( pu_c_av ) )  THEN
            CALL wrd_write_string( 'pu_c_av' )
            WRITE ( 14 )  pu_c_av
        ENDIF
        IF ( ALLOCATED( pv_c_av ) )  THEN
            CALL wrd_write_string( 'pv_c_av' )
            WRITE ( 14 )  pv_c_av
        ENDIF
        IF ( ALLOCATED( pw_c_av ) )  THEN
            CALL wrd_write_string( 'pw_c_av' )
            WRITE ( 14 )  pw_c_av
        ENDIF
        IF ( ALLOCATED( buo_av ) )  THEN
            CALL wrd_write_string( 'buo_av' )
            WRITE ( 14 )  buo_av
        ENDIF
        IF ( ALLOCATED( tauijSij_av ) )  THEN
            CALL wrd_write_string( 'tauijSij_av' )
            WRITE ( 14 )  tauijSij_av
        ENDIF
        IF ( ALLOCATED( Ptw_av ) )  THEN
            CALL wrd_write_string( 'Ptw_av' )
            WRITE ( 14 )  Ptw_av
        ENDIF
        IF ( ALLOCATED( Pwtm_av ) )  THEN
            CALL wrd_write_string( 'Pwtm_av' )
            WRITE ( 14 )  Pwtm_av
        ENDIF
        ! EOC - maas

!       IF ( ALLOCATED( u2_av ) )  THEN
!          CALL wrd_write_string( 'u2_av' )
!          WRITE ( 14 )  u2_av
!       ENDIF

       IF ( ALLOCATED( wu_sgs ) )  THEN
          CALL wrd_write_string( 'wu_sgs' )
          WRITE ( 14 )  wu_sgs
       ENDIF

       IF ( ALLOCATED( wu_sgs_av ) )  THEN
          CALL wrd_write_string( 'wu_sgs_av' )
          WRITE ( 14 )  wu_sgs_av
       ENDIF

       IF ( ALLOCATED( wv_sgs ) )  THEN
          CALL wrd_write_string( 'wv_sgs' )
          WRITE ( 14 )  wv_sgs
       ENDIF

       IF ( ALLOCATED( wv_sgs_av ) )  THEN
          CALL wrd_write_string( 'wv_sgs_av' )
          WRITE ( 14 )  wv_sgs_av
       ENDIF

       IF ( ALLOCATED( wpt_sgs ) )  THEN
          CALL wrd_write_string( 'wpt_sgs' )
          WRITE ( 14 )  wpt_sgs
       ENDIF

       IF ( ALLOCATED( wpt_sgs_av ) )  THEN
          CALL wrd_write_string( 'wpt_sgs_av' )
          WRITE ( 14 )  wpt_sgs_av
       ENDIF

    ELSEIF ( restart_data_format_output(1:3) == 'mpi' )  THEN

!       IF ( ALLOCATED( u2_av ) )  CALL wrd_mpi_io( 'u2_av', u2_av )

       ! BOC - maas
       IF ( ALLOCATED( u_c_av ) )  CALL wrd_mpi_io( 'u_c_av', u_c_av )
       IF ( ALLOCATED( v_c_av ) )  CALL wrd_mpi_io( 'v_c_av', v_c_av )
       IF ( ALLOCATED( w_c_av ) )  CALL wrd_mpi_io( 'w_c_av', w_c_av )
       IF ( ALLOCATED( uu_c_av ) )  CALL wrd_mpi_io( 'uu_c_av', uu_c_av )
       IF ( ALLOCATED( uv_c_av ) )  CALL wrd_mpi_io( 'uv_c_av', uv_c_av )
       IF ( ALLOCATED( uw_c_av ) )  CALL wrd_mpi_io( 'uw_c_av', uw_c_av )
       IF ( ALLOCATED( vv_c_av ) )  CALL wrd_mpi_io( 'vv_c_av', vv_c_av )
       IF ( ALLOCATED( vw_c_av ) )  CALL wrd_mpi_io( 'vw_c_av', vw_c_av )
       IF ( ALLOCATED( ww_c_av ) )  CALL wrd_mpi_io( 'ww_c_av', ww_c_av )
       IF ( ALLOCATED( uuu_c_av ) )  CALL wrd_mpi_io( 'uuu_c_av', uuu_c_av )
       IF ( ALLOCATED( uuv_c_av ) )  CALL wrd_mpi_io( 'uuv_c_av', uuv_c_av )
       IF ( ALLOCATED( uuw_c_av ) )  CALL wrd_mpi_io( 'uuw_c_av', uuw_c_av )
       IF ( ALLOCATED( uvv_c_av ) )  CALL wrd_mpi_io( 'uvv_c_av', uvv_c_av )
       IF ( ALLOCATED( uww_c_av ) )  CALL wrd_mpi_io( 'uww_c_av', uww_c_av )
       IF ( ALLOCATED( vvv_c_av ) )  CALL wrd_mpi_io( 'vvv_c_av', vvv_c_av )
       IF ( ALLOCATED( vvw_c_av ) )  CALL wrd_mpi_io( 'vvw_c_av', vvw_c_av )
       IF ( ALLOCATED( vww_c_av ) )  CALL wrd_mpi_io( 'vww_c_av', vww_c_av )
       IF ( ALLOCATED( www_c_av ) )  CALL wrd_mpi_io( 'www_c_av', www_c_av )
       IF ( ALLOCATED( utau11_av ) )  CALL wrd_mpi_io( 'utau11_av', utau11_av )
       IF ( ALLOCATED( utau12_av ) )  CALL wrd_mpi_io( 'utau12_av', utau12_av )
       IF ( ALLOCATED( utau13_av ) )  CALL wrd_mpi_io( 'utau13_av', utau13_av )
       IF ( ALLOCATED( vtau12_av ) )  CALL wrd_mpi_io( 'vtau12_av', vtau12_av )
       IF ( ALLOCATED( vtau22_av ) )  CALL wrd_mpi_io( 'vtau22_av', vtau22_av )
       IF ( ALLOCATED( vtau23_av ) )  CALL wrd_mpi_io( 'vtau23_av', vtau23_av )
       IF ( ALLOCATED( wtau13_av ) )  CALL wrd_mpi_io( 'wtau13_av', wtau13_av )
       IF ( ALLOCATED( wtau23_av ) )  CALL wrd_mpi_io( 'wtau23_av', wtau23_av )
       IF ( ALLOCATED( wtau33_av ) )  CALL wrd_mpi_io( 'wtau33_av', wtau33_av )
       IF ( ALLOCATED( pu_c_av ) )  CALL wrd_mpi_io( 'pu_c_av', pu_c_av )
       IF ( ALLOCATED( pv_c_av ) )  CALL wrd_mpi_io( 'pv_c_av', pv_c_av )
       IF ( ALLOCATED( pw_c_av ) )  CALL wrd_mpi_io( 'pw_c_av', pw_c_av )
       IF ( ALLOCATED( buo_av ) )  CALL wrd_mpi_io( 'buo_av', buo_av )
       IF ( ALLOCATED( tauijSij_av ) )  CALL wrd_mpi_io( 'tauijSij_av', tauijSij_av )
       IF ( ALLOCATED( Ptw_av ) )  CALL wrd_mpi_io( 'Ptw_av', Ptw_av )
       IF ( ALLOCATED( Pwtm_av ) )  CALL wrd_mpi_io( 'Pwtm_av', Pwtm_av )
       ! EOC - maas

       IF ( ALLOCATED( wu_sgs ) )       CALL wrd_mpi_io( 'wu_sgs', wu_sgs )
       IF ( ALLOCATED( wu_sgs_av ) )    CALL wrd_mpi_io( 'wu_sgs_av', wu_sgs_av )
       IF ( ALLOCATED( wv_sgs ) )       CALL wrd_mpi_io( 'wv_sgs', wv_sgs )
       IF ( ALLOCATED( wv_sgs_av ) )    CALL wrd_mpi_io( 'wv_sgs_av', wv_sgs_av )
       IF ( ALLOCATED( wpt_sgs ) )      CALL wrd_mpi_io( 'wpt_sgs', wpt_sgs )
       IF ( ALLOCATED( wpt_sgs_av ) )   CALL wrd_mpi_io( 'wpt_sgs_av', wpt_sgs_av )
    ENDIF
    ! EOC - Xu

 END SUBROUTINE user_wrd_local


!--------------------------------------------------------------------------------------------------!
! Description:
! ------------
!> Execution of user-defined actions at the end of a job.
!--------------------------------------------------------------------------------------------------!
 SUBROUTINE user_last_actions

!
!-- Here the user-defined actions at the end of a job might follow.


 END SUBROUTINE user_last_actions

 END MODULE user
