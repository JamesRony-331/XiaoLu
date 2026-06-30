package com.working.demo.service;

import com.working.demo.entity.dto.activity.ActivityCancelDTO;
import com.working.demo.entity.dto.activity.ActivityRegisterDTO;
import com.working.demo.entity.vo.activity.ActivityRegistrationVO;

import java.util.List;

public interface ActivityRegistrationService {

    ActivityRegistrationVO register(Integer userId, ActivityRegisterDTO registerDTO);

    ActivityRegistrationVO cancel(Integer userId, ActivityCancelDTO cancelDTO);

    List<ActivityRegistrationVO> listByUserId(Integer userId);
}
